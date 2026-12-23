
from fastapi import FastAPI, Query, Path as ApiPath, HTTPException
from pydantic import BaseModel, Field
from typing import Optional
import sqlite3
import os

app = FastAPI(
    title="Child Care and Adoption Record Management System",
    description="API for managing child care records",
    version="1.0"
)

# Database configuration
DB_PATH = os.getenv("DB_PATH", "children.db")


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


# Request model and validation
class ChildRecord(BaseModel):
    child_name: str = Field(min_length=1)
    age: int = Field(ge=0, le=18)
    gender: str
    health_status: str
    education_status: str
    care_home_name: str = Field(min_length=1)
    admission_date: str
    care_status: str


# Create database table
def create_table():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS children (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                child_name TEXT NOT NULL,
                age INTEGER NOT NULL,
                gender TEXT NOT NULL,
                health_status TEXT NOT NULL,
                education_status TEXT NOT NULL,
                care_home_name TEXT NOT NULL,
                admission_date TEXT NOT NULL,
                care_status TEXT NOT NULL
            )
        """)

        count = connection.execute(
            "SELECT COUNT(*) FROM children"
        ).fetchone()[0]

        if count == 0:
            sample_children = [
                ("Rohith", 8, "Male", "Healthy", "School Enrolled",
                 "Sunshine Child Care Home", "2026-10-10", "In Care"),
                ("Prasanna", 10, "Female", "Healthy", "School Enrolled",
                 "Sunshine Child Care Home", "2026-09-15", "Under Review"),
                ("Tanay", 6, "Male", "Needs Medical Attention", "Not Enrolled",
                 "Little Stars Care Home", "2026-11-05", "In Care"),
                ("Dimple", 5, "Female", "Healthy", "School Enrolled",
                 "Little Stars Care Home", "2026-12-01", "Placed"),
                ("Akhil", 12, "Male", "Healthy", "Not Enrolled",
                 "Sunshine Child Care Home", "2026-08-20", "In Care")
            ]

            connection.executemany("""
                INSERT INTO children (
                    child_name, age, gender, health_status,
                    education_status, care_home_name, admission_date,
                    care_status
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, sample_children)


create_table()


def row_to_dict(row):
    return dict(row)


# 1. Home API
@app.get("/")
def home():
    return {
        "message": "Welcome to Child Care Management System",
        "status": "API is running"
    }


# 2. Get all children
@app.get("/children")
def get_all_children():
    with get_connection() as connection:
        rows = connection.execute(
            "SELECT * FROM children ORDER BY id"
        ).fetchall()

    return [row_to_dict(row) for row in rows]


# 3. Filter children
# Keep this route above /children/{child_id}
@app.get("/children/filter")
def filter_children(
    child_name: Optional[str] = Query(None),
    gender: Optional[str] = Query(None),
    health_status: Optional[str] = Query(None),
    education_status: Optional[str] = Query(None),
    care_home_name: Optional[str] = Query(None),
    care_status: Optional[str] = Query(None),
    min_age: Optional[int] = Query(None, ge=0, le=18),
    max_age: Optional[int] = Query(None, ge=0, le=18)
):
    if min_age is not None and max_age is not None and min_age > max_age:
        raise HTTPException(
            status_code=400,
            detail="Minimum age cannot be greater than maximum age"
        )

    query = "SELECT * FROM children WHERE 1=1"
    values = []

    if child_name:
        query += " AND LOWER(child_name) LIKE LOWER(?)"
        values.append("%" + child_name + "%")

    if gender:
        query += " AND LOWER(gender) = LOWER(?)"
        values.append(gender)

    if health_status:
        query += " AND LOWER(health_status) = LOWER(?)"
        values.append(health_status)

    if education_status:
        query += " AND LOWER(education_status) = LOWER(?)"
        values.append(education_status)

    if care_home_name:
        query += " AND LOWER(care_home_name) LIKE LOWER(?)"
        values.append("%" + care_home_name + "%")

    if care_status:
        query += " AND LOWER(care_status) = LOWER(?)"
        values.append(care_status)

    if min_age is not None:
        query += " AND age >= ?"
        values.append(min_age)

    if max_age is not None:
        query += " AND age <= ?"
        values.append(max_age)

    query += " ORDER BY id"

    with get_connection() as connection:
        rows = connection.execute(query, values).fetchall()

    return [row_to_dict(row) for row in rows]


# 4. Get child by ID
@app.get("/children/{child_id}")
def get_child_by_id(child_id: int = ApiPath(..., ge=1)):
    with get_connection() as connection:
        row = connection.execute(
            "SELECT * FROM children WHERE id = ?",
            (child_id,)
        ).fetchone()

    if row is None:
        raise HTTPException(status_code=404, detail="Child not found")

    return row_to_dict(row)


# 5. Add new child
@app.post("/children", status_code=201)
def add_child(child: ChildRecord):
    data = child.model_dump()

    data["child_name"] = data["child_name"].strip()
    data["care_home_name"] = data["care_home_name"].strip()

    if not data["child_name"] or not data["care_home_name"]:
        raise HTTPException(
            status_code=400,
            detail="Child name and care home name cannot be empty"
        )

    with get_connection() as connection:
        cursor = connection.execute("""
            INSERT INTO children (
                child_name, age, gender, health_status,
                education_status, care_home_name, admission_date,
                care_status
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            data["child_name"], data["age"], data["gender"],
            data["health_status"], data["education_status"],
            data["care_home_name"], data["admission_date"],
            data["care_status"]
        ))

        new_id = cursor.lastrowid

        row = connection.execute(
            "SELECT * FROM children WHERE id = ?",
            (new_id,)
        ).fetchone()

    return {
        "message": "Child record added successfully",
        "child": row_to_dict(row)
    }


# 6. Update child
@app.put("/children/{child_id}")
def update_child(child_id: int, child: ChildRecord):
    data = child.model_dump()

    data["child_name"] = data["child_name"].strip()
    data["care_home_name"] = data["care_home_name"].strip()

    if not data["child_name"] or not data["care_home_name"]:
        raise HTTPException(
            status_code=400,
            detail="Child name and care home name cannot be empty"
        )

    with get_connection() as connection:
        existing = connection.execute(
            "SELECT id FROM children WHERE id = ?",
            (child_id,)
        ).fetchone()

        if existing is None:
            raise HTTPException(status_code=404, detail="Child not found")

        connection.execute("""
            UPDATE children SET
                child_name = ?, age = ?, gender = ?, health_status = ?,
                education_status = ?, care_home_name = ?, admission_date = ?,
                care_status = ?
            WHERE id = ?
        """, (
            data["child_name"], data["age"], data["gender"],
            data["health_status"], data["education_status"],
            data["care_home_name"], data["admission_date"],
            data["care_status"], child_id
        ))

        row = connection.execute(
            "SELECT * FROM children WHERE id = ?",
            (child_id,)
        ).fetchone()

    return {
        "message": "Child record updated successfully",
        "child": row_to_dict(row)
    }


# 7. Delete child
@app.delete("/children/{child_id}")
def delete_child(child_id: int = ApiPath(..., ge=1)):
    with get_connection() as connection:
        existing = connection.execute(
            "SELECT id FROM children WHERE id = ?",
            (child_id,)
        ).fetchone()

        if existing is None:
            raise HTTPException(status_code=404, detail="Child not found")

        connection.execute(
            "DELETE FROM children WHERE id = ?",
            (child_id,)
        )

    return {
        "message": "Child record deleted successfully"
    }
