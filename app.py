
import streamlit as st
import requests
import pandas as pd
from datetime import date

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Child Care Management System",
    page_icon="🏠",
    layout="wide"
)

# --------------------------------------------------
# CUSTOM DESIGN
# --------------------------------------------------

st.markdown("""
<style>
.stApp {
    background-color: #f4f8f7;
}

.main-title {
    font-size: 32px;
    font-weight: bold;
    color: #145c55;
}

.subtitle {
    color: #64748b;
    font-size: 15px;
}

.metric-card {
    background-color: white;
    padding: 22px;
    border-radius: 12px;
    border-left: 5px solid #159b8e;
    box-shadow: 0 2px 8px rgba(0,0,0,0.06);
}

.metric-label {
    color: #64748b;
    font-size: 14px;
}

.metric-value {
    color: #145c55;
    font-size: 30px;
    font-weight: bold;
}

.section-title {
    color: #145c55;
    font-size: 23px;
    font-weight: bold;
}

.stButton button {
    background-color: #16877d;
    color: white;
    border-radius: 8px;
    border: none;
    padding: 8px 18px;
}

.stButton button:hover {
    background-color: #11675f;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# BACKEND CONNECTION
# --------------------------------------------------

st.sidebar.title("🏠 Child Care System")
st.sidebar.caption("Child Care and Adoption Record Management")

BASE_URL = st.sidebar.text_input(
    "Backend URL",
    value="https://child-care-and-adoption-record-uv1k.onrender.com"
).rstrip("/")


# --------------------------------------------------
# API FUNCTIONS
# --------------------------------------------------

def get_children():
    try:
        response = requests.get(
            f"{BASE_URL}/children",
            timeout=10
        )

        if response.status_code == 200:
            return response.json()

        st.error(f"Unable to get records: {response.text}")
        return []

    except requests.exceptions.RequestException:
        st.error("Backend is not connected. Please start your FastAPI server.")
        return []


def add_child(child_data):
    try:
        response = requests.post(
            f"{BASE_URL}/children",
            json=child_data,
            timeout=10
        )

        if response.status_code in [200, 201]:
            st.success("Child record added successfully!")
            st.rerun()
        else:
            st.error(response.text)

    except requests.exceptions.RequestException:
        st.error("Unable to connect to backend.")


def search_children(filters):
    try:
        response = requests.get(
            f"{BASE_URL}/children/filter",
            params=filters,
            timeout=10
        )

        if response.status_code == 200:
            return response.json()

        st.error(response.text)
        return []

    except requests.exceptions.RequestException:
        st.error("Unable to connect to backend.")
        return []


def update_child(child_id, child_data):
    try:
        response = requests.put(
            f"{BASE_URL}/children/{child_id}",
            json=child_data,
            timeout=10
        )

        if response.status_code == 200:
            st.success("Child record updated successfully!")
            st.rerun()
        else:
            st.error(response.text)

    except requests.exceptions.RequestException:
        st.error("Unable to connect to backend.")


def delete_child(child_id):
    try:
        response = requests.delete(
            f"{BASE_URL}/children/{child_id}",
            timeout=10
        )

        if response.status_code == 200:
            st.success("Child record deleted successfully!")
            st.rerun()
        else:
            st.error(response.text)

    except requests.exceptions.RequestException:
        st.error("Unable to connect to backend.")


# --------------------------------------------------
# COMMON OPTIONS
# --------------------------------------------------

GENDER_OPTIONS = ["Male", "Female", "Other"]

HEALTH_OPTIONS = [
    "Healthy",
    "Needs Medical Attention"
]

EDUCATION_OPTIONS = [
    "School Enrolled",
    "Not Enrolled"
]

CARE_OPTIONS = [
    "In Care",
    "Under Review",
    "Placed"
]


# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "View Records",
        "Search Records",
        "Add Record",
        "Update Record",
        "Delete Record"
    ]
)

st.sidebar.markdown("---")
st.sidebar.caption("Child Care Management System")


# --------------------------------------------------
# GET ALL RECORDS
# --------------------------------------------------

children = get_children()


# --------------------------------------------------
# PAGE 1: DASHBOARD
# --------------------------------------------------

if page == "Dashboard":

    st.markdown(
        '<p class="main-title">🏠 Child Care Dashboard</p>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="subtitle">Overview of child care and adoption records</p>',
        unsafe_allow_html=True
    )

    st.markdown("---")

    total_children = len(children)

    in_care = sum(
        1 for child in children
        if child.get("care_status") == "In Care"
    )

    under_review = sum(
        1 for child in children
        if child.get("care_status") == "Under Review"
    )

    placed = sum(
        1 for child in children
        if child.get("care_status") == "Placed"
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Total Children</div>
            <div class="metric-value">{total_children}</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">In Care</div>
            <div class="metric-value">{in_care}</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Under Review</div>
            <div class="metric-value">{under_review}</div>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Placed</div>
            <div class="metric-value">{placed}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown(
        '<p class="section-title">📊 Child Care Statistics</p>',
        unsafe_allow_html=True
    )

    if children:
        df = pd.DataFrame(children)

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Care Status Distribution")

            status_data = (
                df["care_status"]
                .value_counts()
                .rename_axis("Care Status")
                .reset_index(name="Number of Children")
            )

            st.bar_chart(
                status_data,
                x="Care Status",
                y="Number of Children",
                width="stretch"
            )

        with col2:
            st.subheader("Gender Distribution")

            gender_data = (
                df["gender"]
                .value_counts()
                .rename_axis("Gender")
                .reset_index(name="Number of Children")
            )

            st.bar_chart(
                gender_data,
                x="Gender",
                y="Number of Children",
                width="stretch"
            )

        st.markdown("---")
        st.subheader("Recent Child Records")

        st.dataframe(
            df,
            width="stretch",
            hide_index=True
        )

    else:
        st.info("No child records available.")


# --------------------------------------------------
# PAGE 2: VIEW RECORDS
# --------------------------------------------------

elif page == "View Records":

    st.markdown(
        '<p class="main-title">📋 Child Records</p>',
        unsafe_allow_html=True
    )

    if children:
        df = pd.DataFrame(children)

        st.write(f"Total records: **{len(df)}**")

        st.dataframe(
            df,
            width="stretch",
            hide_index=True
        )

    else:
        st.info("No child records found.")


# --------------------------------------------------
# PAGE 3: SEARCH RECORDS
# --------------------------------------------------

elif page == "Search Records":

    st.markdown(
        '<p class="main-title">🔍 Search Child Records</p>',
        unsafe_allow_html=True
    )

    st.write("Use the filters below to find child records.")

    with st.form("search_form"):

        col1, col2 = st.columns(2)

        with col1:
            child_name = st.text_input("Child Name")

            gender = st.selectbox(
                "Gender",
                ["All"] + GENDER_OPTIONS
            )

            health_status = st.selectbox(
                "Health Status",
                ["All"] + HEALTH_OPTIONS
            )

            min_age = st.number_input(
                "Minimum Age",
                min_value=0,
                max_value=18,
                value=0
            )

        with col2:
            education_status = st.selectbox(
                "Education Status",
                ["All"] + EDUCATION_OPTIONS
            )

            care_home_name = st.text_input("Care Home Name")

            care_status = st.selectbox(
                "Care Status",
                ["All"] + CARE_OPTIONS
            )

            max_age = st.number_input(
                "Maximum Age",
                min_value=0,
                max_value=18,
                value=18
            )

        search_button = st.form_submit_button(
            "🔍 Search Records"
        )

    if search_button:

        if min_age > max_age:
            st.warning("Minimum age cannot be greater than maximum age.")

        else:
            filters = {
                "child_name": child_name,
                "gender": gender if gender != "All" else None,
                "health_status": health_status if health_status != "All" else None,
                "education_status": education_status if education_status != "All" else None,
                "care_home_name": care_home_name,
                "care_status": care_status if care_status != "All" else None,
                "min_age": min_age,
                "max_age": max_age
            }

            filters = {
                key: value
                for key, value in filters.items()
                if value is not None and value != ""
            }

            results = search_children(filters)

            if results:
                st.success(f"{len(results)} record(s) found.")

                st.dataframe(
                    pd.DataFrame(results),
                    width="stretch",
                    hide_index=True
                )
            else:
                st.warning("No matching records found.")


# --------------------------------------------------
# PAGE 4: ADD RECORD
# --------------------------------------------------

elif page == "Add Record":

    st.markdown(
        '<p class="main-title">➕ Add Child Record</p>',
        unsafe_allow_html=True
    )

    st.write("Enter the child's details below.")

    with st.form("add_form"):

        col1, col2 = st.columns(2)

        with col1:
            child_name = st.text_input("Child Name")

            age = st.number_input(
                "Age",
                min_value=0,
                max_value=18,
                value=5
            )

            gender = st.selectbox(
                "Gender",
                GENDER_OPTIONS
            )

            health_status = st.selectbox(
                "Health Status",
                HEALTH_OPTIONS
            )

        with col2:
            education_status = st.selectbox(
                "Education Status",
                EDUCATION_OPTIONS
            )

            care_home_name = st.text_input("Care Home Name")

            admission_date = st.date_input(
                "Admission Date",
                value=date.today()
            )

            care_status = st.selectbox(
                "Care Status",
                CARE_OPTIONS
            )

        submit = st.form_submit_button(
            "➕ Add Child Record"
        )

    if submit:

        if not child_name.strip():
            st.warning("Please enter the child's name.")

        elif not care_home_name.strip():
            st.warning("Please enter the care home name.")

        else:
            child_data = {
                "child_name": child_name.strip(),
                "age": age,
                "gender": gender,
                "health_status": health_status,
                "education_status": education_status,
                "care_home_name": care_home_name.strip(),
                "admission_date": admission_date.isoformat(),
                "care_status": care_status
            }

            add_child(child_data)


# --------------------------------------------------
# PAGE 5: UPDATE RECORD
# --------------------------------------------------

elif page == "Update Record":

    st.markdown(
        '<p class="main-title">✏️ Update Child Record</p>',
        unsafe_allow_html=True
    )

    if children:

        child_options = {
            f'{child["child_name"]} (ID: {child["id"]})': child
            for child in children
        }

        selected_child = st.selectbox(
            "Select Child Record",
            list(child_options.keys())
        )

        child = child_options[selected_child]

        st.info(f"Updating record for: {child['child_name']}")

        with st.form("update_form"):

            col1, col2 = st.columns(2)

            with col1:
                child_name = st.text_input(
                    "Child Name",
                    value=child["child_name"]
                )

                age = st.number_input(
                    "Age",
                    min_value=0,
                    max_value=18,
                    value=int(child["age"])
                )

                gender = st.selectbox(
                    "Gender",
                    GENDER_OPTIONS,
                    index=GENDER_OPTIONS.index(child["gender"])
                    if child["gender"] in GENDER_OPTIONS else 0
                )

                health_status = st.selectbox(
                    "Health Status",
                    HEALTH_OPTIONS,
                    index=HEALTH_OPTIONS.index(child["health_status"])
                    if child["health_status"] in HEALTH_OPTIONS else 0
                )

            with col2:
                education_status = st.selectbox(
                    "Education Status",
                    EDUCATION_OPTIONS,
                    index=EDUCATION_OPTIONS.index(child["education_status"])
                    if child["education_status"] in EDUCATION_OPTIONS else 0
                )

                care_home_name = st.text_input(
                    "Care Home Name",
                    value=child["care_home_name"]
                )

                try:
                    current_date = date.fromisoformat(
                        child["admission_date"]
                    )
                except (ValueError, TypeError):
                    current_date = date.today()

                admission_date = st.date_input(
                    "Admission Date",
                    value=current_date
                )

                care_status = st.selectbox(
                    "Care Status",
                    CARE_OPTIONS,
                    index=CARE_OPTIONS.index(child["care_status"])
                    if child["care_status"] in CARE_OPTIONS else 0
                )

            update_button = st.form_submit_button(
                "💾 Update Record"
            )

        if update_button:

            if not child_name.strip():
                st.warning("Child name cannot be empty.")

            elif not care_home_name.strip():
                st.warning("Care home name cannot be empty.")

            else:
                updated_data = {
                    "child_name": child_name.strip(),
                    "age": age,
                    "gender": gender,
                    "health_status": health_status,
                    "education_status": education_status,
                    "care_home_name": care_home_name.strip(),
                    "admission_date": admission_date.isoformat(),
                    "care_status": care_status
                }

                update_child(
                    child["id"],
                    updated_data
                )

    else:
        st.info("No records available to update.")


# --------------------------------------------------
# PAGE 6: DELETE RECORD
# --------------------------------------------------

elif page == "Delete Record":

    st.markdown(
        '<p class="main-title">🗑️ Delete Child Record</p>',
        unsafe_allow_html=True
    )

    if children:

        child_options = {
            f'{child["child_name"]} (ID: {child["id"]})': child
            for child in children
        }

        selected_child = st.selectbox(
            "Select Child Record to Delete",
            list(child_options.keys())
        )

        child = child_options[selected_child]

        st.warning(
            f"You selected {child['child_name']}'s record. "
            "Deleting it will permanently remove it from the database."
        )

        confirm_delete = st.checkbox(
            "I confirm that I want to delete this record."
        )

        if st.button("🗑️ Delete Record"):

            if confirm_delete:
                delete_child(child["id"])
            else:
                st.warning("Please confirm before deleting.")

    else:
        st.info("No records available to delete.")


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("---")

st.markdown(
    """
    <div style="text-align:center; color:#64748b;">
        Child Care and Adoption Record Management System
        <br>
        Developed using Python, FastAPI, Streamlit and SQLite
    </div>
    """,
    unsafe_allow_html=True
)
