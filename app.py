import streamlit as st
import requests
import pandas as pd
from datetime import date

# -------------------------------------------------
# Page configuration
# -------------------------------------------------
st.set_page_config(
    page_title="Child Care Management System",
    page_icon="👶",
    layout="wide"
)

# Backend API URL
BASE_URL = "https://child-care-and-adoption-record-9oer.onrender.com"

# -------------------------------------------------
# Simple page styling
# -------------------------------------------------
st.markdown(
    """
    <style>
    .main-title {
        color: #245B55;
        font-size: 32px;
        font-weight: 700;
        margin-bottom: 4px;
    }
    .sub-title {
        color: #687773;
        font-size: 16px;
        margin-bottom: 22px;
    }
    div.stButton > button,
    div.stFormSubmitButton > button {
        border-radius: 8px;
        font-weight: 600;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# -------------------------------------------------
# Helper functions
# -------------------------------------------------
def show_error(response):
    try:
        st.error(response.json())
    except ValueError:
        st.error(f"Request failed: {response.status_code}")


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

    except requests.exceptions.RequestException as error:
        st.error(f"Backend connection failed: {error}")

    return []


def display_records(records):
    """Display records with easy-to-read column headings."""
    if records:
        df = pd.DataFrame(records)

        column_names = {
            "id": "ID",
            "child_name": "Child Name",
            "age": "Age",
            "gender": "Gender",
            "health_status": "Health Status",
            "education_status": "Education Status",
            "care_home_name": "Care Home",
            "admission_date": "Admission Date",
            "care_status": "Care Status"
        }

        df = df.rename(columns=column_names)
        st.dataframe(df, width="stretch", hide_index=True)
    else:
        st.info("No child records found.")


# -------------------------------------------------
# Sidebar navigation
# -------------------------------------------------
st.sidebar.title("👶 Child Care")
st.sidebar.caption("Record Management System")
st.sidebar.divider()

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "View Records",
        "Add Record",
        "Search Records",
        "Update Record",
        "Delete Record"
    ]
)

st.sidebar.divider()
st.sidebar.caption("Child Care Management System")
st.sidebar.caption("Educational Demo")

# -------------------------------------------------
# Main heading
# -------------------------------------------------
st.markdown(
    '<div class="main-title">Child Care and Adoption Record Management System</div>',
    unsafe_allow_html=True
)
st.markdown(
    '<div class="sub-title">Manage child care records through a simple interface.</div>',
    unsafe_allow_html=True
)
st.divider()

# Fetch records for the selected page
children = get_children()

# -------------------------------------------------
# 1. DASHBOARD
# -------------------------------------------------
if page == "Dashboard":
    st.header("Dashboard")
    st.write("Quick overview of the child care records.")

    total_children = len(children)
    in_care_count = sum(
        1 for child in children if child.get("care_status") == "In Care"
    )
    review_count = sum(
        1 for child in children if child.get("care_status") == "Under Review"
    )
    placed_count = sum(
        1 for child in children if child.get("care_status") == "Placed"
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Children", total_children)
    col2.metric("Currently in Care", in_care_count)
    col3.metric("Under Review", review_count)
    col4.metric("Placed", placed_count)

    st.divider()
    st.subheader("Recent Child Records")

    if children:
        display_records(children[:5])
        st.caption("Showing up to the five most recently returned records.")
    else:
        st.info("No child records are available yet.")

    if st.button("Refresh Dashboard"):
        st.rerun()

# -------------------------------------------------
# 2. VIEW ALL CHILD RECORDS
# -------------------------------------------------
elif page == "View Records":
    st.header("All Child Care Records")

    if st.button("Refresh Records"):
        st.rerun()

    if children:
        display_records(children)
        st.success(f"Total records: {len(children)}")
    else:
        st.info("No child records found.")

# -------------------------------------------------
# 3. ADD NEW CHILD RECORD
# -------------------------------------------------
elif page == "Add Record":
    st.header("Add New Child Record")
    st.write("Enter the child's personal and care information.")

    with st.form("add_child_form"):
        st.subheader("Personal Information")
        col1, col2 = st.columns(2)

        with col1:
            child_name = st.text_input("Child Name")
            age = st.number_input(
                "Age",
                min_value=0,
                max_value=18,
                step=1
            )

        with col2:
            gender = st.selectbox(
                "Gender",
                ["Male", "Female", "Other"]
            )
            admission_date = st.date_input(
                "Admission Date",
                value=date.today()
            )

        st.divider()
        st.subheader("Care Information")
        col3, col4 = st.columns(2)

        with col3:
            health_status = st.selectbox(
                "Health Status",
                ["Healthy", "Needs Medical Attention"]
            )
            education_status = st.selectbox(
                "Education Status",
                ["School Enrolled", "Not Enrolled"]
            )

        with col4:
            care_home_name = st.text_input("Care Home Name")
            care_status = st.selectbox(
                "Care Status",
                ["In Care", "Placed", "Under Review"]
            )

        submit = st.form_submit_button("Add Child Record")

    if submit:
        if not child_name.strip() or not care_home_name.strip():
            st.warning("Please enter the child name and care home name.")
        else:
            child_data = {
                "child_name": child_name.strip(),
                "age": int(age),
                "gender": gender,
                "health_status": health_status,
                "education_status": education_status,
                "care_home_name": care_home_name.strip(),
                "admission_date": str(admission_date),
                "care_status": care_status
            }

            try:
                response = requests.post(
                    BASE_URL + "/children",
                    json=child_data,
                    timeout=30
                )

                if response.status_code in [200, 201]:
                    st.success("Child record added successfully!")
                else:
                    show_error(response)

            except requests.exceptions.RequestException as error:
                st.error(f"Cannot connect to backend: {error}")

# -------------------------------------------------
# 4. SEARCH / FILTER CHILD RECORDS
# -------------------------------------------------
elif page == "Search Records":
    st.header("Search Child Records")
    st.write("Use one or more filters to find a child record.")

    with st.form("search_form"):
        col1, col2 = st.columns(2)

        with col1:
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

        with col2:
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

        search = st.form_submit_button("Search Records")

    if search:
        if min_age > max_age:
            st.warning("Minimum age cannot be greater than maximum age.")
        else:
            params = {
                "min_age": int(min_age),
                "max_age": int(max_age)
            }

            if search_name.strip():
                params["child_name"] = search_name.strip()

            if search_gender != "All":
                params["gender"] = search_gender

            if search_health != "All":
                params["health_status"] = search_health

            if search_education != "All":
                params["education_status"] = search_education

            if search_care_home.strip():
                params["care_home_name"] = search_care_home.strip()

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

                    if isinstance(result, list) and result:
                        display_records(result)
                        st.success(
                            f"{len(result)} matching records found."
                        )
                    elif isinstance(result, list):
                        st.info("No matching records found.")
                    else:
                        st.error("Unexpected response received from backend.")
                else:
                    show_error(response)

            except requests.exceptions.RequestException as error:
                st.error(f"Cannot connect to backend: {error}")

# -------------------------------------------------
# 5. UPDATE CHILD RECORD
# -------------------------------------------------
elif page == "Update Record":
    st.header("Update Child Record")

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

        st.write(f"Updating record for: **{selected_child['child_name']}**")

        with st.form("update_child_form"):
            st.subheader("Personal Information")
            col1, col2 = st.columns(2)

            with col1:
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

            with col2:
                gender_options = ["Male", "Female", "Other"]
                current_gender = selected_child["gender"]
                gender_index = (
                    gender_options.index(current_gender)
                    if current_gender in gender_options else 0
                )
                new_gender = st.selectbox(
                    "Gender",
                    gender_options,
                    index=gender_index
                )

                new_date = st.date_input(
                    "Admission Date",
                    value=date.fromisoformat(
                        selected_child["admission_date"]
                    )
                )

            st.divider()
            st.subheader("Care Information")
            col3, col4 = st.columns(2)

            with col3:
                health_options = [
                    "Healthy",
                    "Needs Medical Attention"
                ]
                current_health = selected_child["health_status"]
                health_index = (
                    health_options.index(current_health)
                    if current_health in health_options else 0
                )
                new_health = st.selectbox(
                    "Health Status",
                    health_options,
                    index=health_index
                )

                education_options = [
                    "School Enrolled",
                    "Not Enrolled"
                ]
                current_education = selected_child["education_status"]
                education_index = (
                    education_options.index(current_education)
                    if current_education in education_options else 0
                )
                new_education = st.selectbox(
                    "Education Status",
                    education_options,
                    index=education_index
                )

            with col4:
                new_care_home = st.text_input(
                    "Care Home Name",
                    value=selected_child["care_home_name"]
                )

                care_options = ["In Care", "Placed", "Under Review"]
                current_care_status = selected_child["care_status"]
                care_index = (
                    care_options.index(current_care_status)
                    if current_care_status in care_options else 0
                )
                new_care_status = st.selectbox(
                    "Care Status",
                    care_options,
                    index=care_index
                )

            update = st.form_submit_button("Update Record")

        if update:
            if not new_name.strip() or not new_care_home.strip():
                st.warning("Please enter the child name and care home name.")
            else:
                updated_data = {
                    "child_name": new_name.strip(),
                    "age": int(new_age),
                    "gender": new_gender,
                    "health_status": new_health,
                    "education_status": new_education,
                    "care_home_name": new_care_home.strip(),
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
                    else:
                        show_error(response)

                except requests.exceptions.RequestException as error:
                    st.error(f"Cannot connect to backend: {error}")
    else:
        st.info("No records available to update.")

# -------------------------------------------------
# 6. DELETE CHILD RECORD
# -------------------------------------------------
elif page == "Delete Record":
    st.header("Delete Child Record")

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

        st.subheader("Selected Record")
        st.write(f"**Child Name:** {selected_child['child_name']}")
        st.write(f"**Age:** {selected_child['age']}")
        st.write(f"**Care Home:** {selected_child['care_home_name']}")
        st.write(f"**Care Status:** {selected_child['care_status']}")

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

                except requests.exceptions.RequestException as error:
                    st.error(f"Cannot connect to backend: {error}")
            else:
                st.warning("Please confirm before deleting.")
    else:
        st.info("No records available to delete.")

# -------------------------------------------------
# Footer
# -------------------------------------------------
st.divider()
st.caption(
    "Child Care and Adoption Record Management System | Educational Demo"
)
