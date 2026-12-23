from fastapi import FastAPI, Query, Path, Body
from typing import Optional

app = FastAPI()

# Sample Child Records
children = [
    {
        "id": 1,
        "child_name": "Rohith",
        "age": 8,
        "gender": "Male",
        "health_status": "Healthy",
        "education_status": "School Enrolled",
        "care_home_name": "Sunshine Child Care Home",
        "admission_date": "2026-10-10",
        "care_status": "In Care"
    },
    {
        "id": 2,
        "child_name": "Prasanna",
        "age": 10,
        "gender": "Female",
        "health_status": "Healthy",
        "education_status": "School Enrolled",
        "care_home_name": "Sunshine Child Care Home",
        "admission_date": "2026-09-15",
        "care_status": "Under Review"
    },
    {
        "id": 3,
        "child_name": "Tanay",
        "age": 6,
        "gender": "Male",
        "health_status": "Needs Medical Attention",
        "education_status": "Not Enrolled",
        "care_home_name": "Little Stars Care Home",
        "admission_date": "2026-11-05",
        "care_status": "In Care"
    },
    {
        "id": 4,
        "child_name": "Dimple",
        "age": 5,
        "gender": "Female",
        "health_status": "Healthy",
        "education_status": "School Enrolled",
        "care_home_name": "Little Stars Care Home",
        "admission_date": "2026-12-01",
        "care_status": "Placed"
    },
    {
        "id": 5,
        "child_name": "Akhil",
        "age": 12,
        "gender": "Male",
        "health_status": "Healthy",
        "education_status": "Not Enrolled",
        "care_home_name": "Sunshine Child Care Home",
        "admission_date": "2026-08-20",
        "care_status": "In Care"
    }
]


# 1. Home API
@app.get("/")
def home():
    return {"message": "Welcome to Child Care Management System"}


# 2. Get All Children
@app.get("/children")
def get_all_children():
    return children


# 3. Filter Children
# Keep this route above /children/{child_id}
@app.get("/children/filter")
def filter_children(
    child_name: Optional[str] = Query(None),
    gender: Optional[str] = Query(None),
    health_status: Optional[str] = Query(None),
    education_status: Optional[str] = Query(None),
    care_home_name: Optional[str] = Query(None),
    care_status: Optional[str] = Query(None),
    min_age: Optional[int] = Query(None),
    max_age: Optional[int] = Query(None)
):
    result = []

    for child in children:

        if child_name is not None:
            if child_name.lower() not in child["child_name"].lower():
                continue

        if gender is not None:
            if gender.lower() != child["gender"].lower():
                continue

        if health_status is not None:
            if health_status.lower() != child["health_status"].lower():
                continue

        if education_status is not None:
            if education_status.lower() != child["education_status"].lower():
                continue

        if care_home_name is not None:
            if care_home_name.lower() not in child["care_home_name"].lower():
                continue

        if care_status is not None:
            if care_status.lower() != child["care_status"].lower():
                continue

        if min_age is not None:
            if child["age"] < min_age:
                continue

        if max_age is not None:
            if child["age"] > max_age:
                continue

        result.append(child)

    return result


# 4. Get Child By ID
@app.get("/children/{child_id}")
def get_child_by_id(child_id: int = Path(...)):
    for child in children:
        if child["id"] == child_id:
            return child

    return {"message": "Child not found"}


# 5. Add New Child Record
@app.post("/children")
def add_child(child: dict = Body(...)):

    required_fields = [
        "child_name",
        "age",
        "gender",
        "health_status",
        "education_status",
        "care_home_name",
        "admission_date",
        "care_status"
    ]

    for field in required_fields:
        if field not in child or child[field] is None or child[field] == "":
            return {"message": field + " is required"}

    if not isinstance(child["age"], int) or isinstance(child["age"], bool):
        return {"message": "Age must be an integer"}

    if child["age"] < 0:
        return {"message": "Age cannot be negative"}

    if len(children) == 0:
        new_id = 1
    else:
        new_id = max(c["id"] for c in children) + 1

    new_child = child.copy()
    new_child["id"] = new_id

    children.append(new_child)

    return {
        "message": "Child record added successfully",
        "child": new_child
    }


# 6. Update Child Record
@app.put("/children/{child_id}")
def update_child(child_id: int = Path(...), child: dict = Body(...)):

    for old_child in children:

        if old_child["id"] == child_id:

            required_fields = [
                "child_name",
                "age",
                "gender",
                "health_status",
                "education_status",
                "care_home_name",
                "admission_date",
                "care_status"
            ]

            for field in required_fields:
                if field not in child or child[field] is None or child[field] == "":
                    return {"message": field + " is required"}

            if not isinstance(child["age"], int) or isinstance(child["age"], bool):
                return {"message": "Age must be an integer"}

            if child["age"] < 0:
                return {"message": "Age cannot be negative"}

            updated_child = child.copy()
            updated_child["id"] = child_id

            old_child.update(updated_child)

            return {
                "message": "Child record updated successfully",
                "child": old_child
            }

    return {"message": "Child not found"}


# 7. Delete Child Record
@app.delete("/children/{child_id}")
def delete_child(child_id: int = Path(...)):

    for child in children:
        if child["id"] == child_id:
            children.remove(child)
            return {"message": "Child record deleted successfully"}

    return {"message": "Child not found"}