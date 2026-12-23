
import streamlit as st
import requests
import pandas as pd
from datetime import date

# Backend API URL
BASE_URL = "https://child-care-and-adoption-record-5zx3.onrender.com"

# Page configuration
st.set_page_config(
    page_title="Child Care Management System",
    page_icon="👶",
    layout="wide"
)

# Main heading
st.title("👶 Child Care and Adoption Record Management System")
st.write("Manage child care records through a simple interface.")
st.divider()


# Function to display API errors
def show_error(response):
    try:
        st.error(response.json())
    except ValueError:
        st.error(f"Request failed: {response.status_code}")


# Function to get all children
def get_children():
    try:
        response = requests.get(BASE_URL + "/children", timeout=30)

        if response.status_code == 200:
            data = response.json()

            if isinstance(data, list):
                return data

            st.error("Backend did not return a list of child records.")
            return []

        show_error(response)

    except requests.exceptions.RequestException as e:
        st.error(f"Backend connection failed: {e}")

    return []


# Create tabs
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "View Records",
    "Add Record",
    "Search Records",
    "Update Record",
    "Delete Record"
])


# 1. VIEW ALL CHILD RECORDS
with tab1:
    st.header("All Child Care Records")

    if st.button("Refresh Records"):
        st.rerun()

    children = get_children()

    if children:
        df = pd.DataFrame(children)

        st.dataframe(
            df,
            width="stretch",
            hide_index=True
        )

        st.success(f"Total records: {len(children)}")

    else:
        st.info("No child records found.")


# 2. ADD NEW CHILD RECORD
with tab2:
    st.header("Add New Child Record")

    with st.form("add_child_form"):

        child_name = st.text_input("Child Name")

        age = st.number_input(
            "Age",
            min_value=0,
            max_value=18,
            step=1
        )

        gender = st.selectbox(
            "Gender",
            ["Male", "Female", "Other"]
        )

        health_status = st.selectbox(
            "Health Status",
            ["Healthy", "Needs Medical Attention"]
        )

        education_status = st.selectbox(
            "Education Status",
            ["School Enrolled", "Not Enrolled"]
        )

        care_home_name = st.text_input("Care Home Name")

        admission_date = st.date_input(
            "Admission Date",
            value=date.today()
        )

        care_status = st.selectbox(
            "Care Status",
            ["In Care", "Placed", "Under Review"]
        )

        submit = st.form_submit_button("Add Child Record")

        if submit:

            if not child_name.strip() or not care_home_name.strip():
                st.warning("Please enter all required details.")

            else:
                child_data = {
                    "child_name": child_name,
                    "age": int(age),
                    "gender": gender,
                    "health_status": health_status,
                    "education_status": education_status,
                    "care_home_name": care_home_name,
                    "admission_date": str(admission_date),
                    "care_status": care_status
                }

                try:
                    response = requests.post(
                    BASE_URL + "/children",
                    json=child_data,
                    timeout=30)

                    if response.status_code in [200, 201]:
                        st.success("Child record added successfully!")
                        st.json(response.json())
                    else:
                        show_error(response)

                except requests.exceptions.RequestException as e:
                    st.error(f"Cannot connect to backend: {e}")


# 3. SEARCH / FILTER CHILD RECORDS
with tab3:
    st.header("Search Child Records")

    with st.form("search_form"):

        search_name = st.text_input("Child Name")

        search_gender = st.selectbox(
            "Gender",
            ["All", "Male", "Female", "Other"]
        )

        search_health = st.selectbox(
            "Health Status",
            ["All", "Healthy", "Needs Medical Attention"]
        )

        search_education = st.selectbox(
            "Education Status",
            ["All", "School Enrolled", "Not Enrolled"]
        )

        search_care_home = st.text_input("Care Home Name")

        search_care_status = st.selectbox(
            "Care Status",
            ["All", "In Care", "Placed", "Under Review"]
        )

        min_age = st.number_input(
            "Minimum Age",
            min_value=0,
            max_value=18,
            value=0
        )

        max_age = st.number_input(
            "Maximum Age",
            min_value=0,
            max_value=18,
            value=18
        )

        search = st.form_submit_button("Search")

        if search:

            if min_age > max_age:
                st.warning("Minimum age cannot be greater than maximum age.")

            else:
                params = {
                    "min_age": int(min_age),
                    "max_age": int(max_age)
                }

                if search_name.strip():
                    params["child_name"] = search_name

                if search_gender != "All":
                    params["gender"] = search_gender

                if search_health != "All":
                    params["health_status"] = search_health

                if search_education != "All":
                    params["education_status"] = search_education

                if search_care_home.strip():
                    params["care_home_name"] = search_care_home

                if search_care_status != "All":
                    params["care_status"] = search_care_status

                try:
                    response = requests.get(
                        BASE_URL + "/children/filter",
                        params=params,
                        timeout=30
                    )

                    if response.status_code == 200:
                        result = response.json()

                        if result:
                            st.dataframe(
                                pd.DataFrame(result),
                                width="stretch",
                                hide_index=True
                            )

                            st.success(
                                f"{len(result)} matching records found."
                            )
                        else:
                            st.info("No matching records found.")

                    else:
                        show_error(response)

                except requests.exceptions.RequestException as e:
                    st.error(f"Cannot connect to backend: {e}")


# 4. UPDATE CHILD RECORD
with tab4:
    st.header("Update Child Record")

    children = get_children()

    if children:

        child_ids = [child["id"] for child in children]

        selected_id = st.selectbox(
            "Select Child ID",
            child_ids,
            key="update_child_id"
        )

        selected_child = next(
            child for child in children
            if child["id"] == selected_id
        )

        with st.form("update_child_form"):

            new_name = st.text_input(
                "Child Name",
                value=selected_child["child_name"]
            )

            new_age = st.number_input(
                "Age",
                min_value=0,
                max_value=18,
                value=int(selected_child["age"]),
                step=1
            )

            new_gender = st.selectbox(
                "Gender",
                ["Male", "Female", "Other"],
                index=["Male", "Female", "Other"].index(
                    selected_child["gender"]
                )
            )

            health_options = [
                "Healthy",
                "Needs Medical Attention"
            ]

            new_health = st.selectbox(
                "Health Status",
                health_options,
                index=health_options.index(
                    selected_child["health_status"]
                )
            )

            education_options = [
                "School Enrolled",
                "Not Enrolled"
            ]

            new_education = st.selectbox(
                "Education Status",
                education_options,
                index=education_options.index(
                    selected_child["education_status"]
                )
            )

            new_care_home = st.text_input(
                "Care Home Name",
                value=selected_child["care_home_name"]
            )

            new_date = st.date_input(
                "Admission Date",
                value=date.fromisoformat(
                    selected_child["admission_date"]
                )
            )

            care_options = [
                "In Care",
                "Placed",
                "Under Review"
            ]

            new_care_status = st.selectbox(
                "Care Status",
                care_options,
                index=care_options.index(
                    selected_child["care_status"]
                )
            )

            update = st.form_submit_button("Update Record")

            if update:

                if not new_name.strip() or not new_care_home.strip():
                    st.warning("Please enter all required details.")

                else:
                    updated_data = {
                        "child_name": new_name,
                        "age": int(new_age),
                        "gender": new_gender,
                        "health_status": new_health,
                        "education_status": new_education,
                        "care_home_name": new_care_home,
                        "admission_date": str(new_date),
                        "care_status": new_care_status
                    }

                    try:
                        response = requests.put(
                            f"{BASE_URL}/children/{selected_id}",
                            json=updated_data,
                            timeout=30
                        )

                        if response.status_code == 200:
                            st.success("Child record updated successfully!")
                            st.json(response.json())
                        else:
                            show_error(response)

                    except requests.exceptions.RequestException as e:
                        st.error(f"Cannot connect to backend: {e}")

    else:
        st.info("No records available to update.")


# 5. DELETE CHILD RECORD
with tab5:
    st.header("Delete Child Record")

    children = get_children()

    if children:

        child_ids = [child["id"] for child in children]

        delete_id = st.selectbox(
            "Select Child ID to Delete",
            child_ids,
            key="delete_child_id"
        )

        selected_child = next(
            child for child in children
            if child["id"] == delete_id
        )

        st.write("Selected Record:")
        st.json(selected_child)

        confirm = st.checkbox(
            "I confirm that I want to delete this record."
        )

        if st.button("Delete Record"):

            if confirm:
                try:
                    response = requests.delete(
                        f"{BASE_URL}/children/{delete_id}",
                        timeout=30
                    )

                    if response.status_code == 200:
                        st.success("Child record deleted successfully!")
                        st.rerun()
                    else:
                        show_error(response)

                except requests.exceptions.RequestException as e:
                    st.error(f"Cannot connect to backend: {e}")

            else:
                st.warning("Please confirm before deleting.")

    else:
        st.info("No records available to delete.")


st.divider()

st.caption(
    "Child Care and Adoption Record Management System | Educational Demo"
)
