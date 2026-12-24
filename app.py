
import streamlit as st
import requests
import pandas as pd
import base64
from pathlib import Path
from datetime import date

# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Child Care Management System",
    page_icon="🏡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================================================
# BACKGROUND IMAGE
# ==================================================

IMAGE_PATH = (
    Path(__file__).parent
    / "assets"
    / "childcare_background.png"
)

if IMAGE_PATH.exists():
    with open(IMAGE_PATH, "rb") as image_file:
        encoded_image = base64.b64encode(
            image_file.read()
        ).decode("utf-8")

    background_style = f"""
        background-image:
            linear-gradient(
                rgba(248, 244, 237, 0.48),
                rgba(248, 244, 237, 0.48)
            ),
            url("data:image/png;base64,{encoded_image}");
    """
else:
    background_style = """
        background:
            linear-gradient(
                135deg,
                #f5e9dc,
                #f3f0e8,
                #e6f0e6
            );
    """

# ==================================================
# CUSTOM CSS DESIGN
# ==================================================

st.markdown(f"""
<style>

@import url(
    'https://fonts.googleapis.com/css2?family=Nunito:wght@400;500;600;700;800&display=swap'
);

html, body, [class*="css"] {{
    font-family: 'Nunito', sans-serif;
}}

.stApp {{
    {background_style}
    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
    background-attachment: fixed;
}}

/* Main content */

[data-testid="stMain"],
[data-testid="stMainBlockContainer"] {{
    background: transparent !important;
}}

/* Sidebar */

[data-testid="stSidebar"] {{
    background: rgba(248, 244, 235, 0.94);
    border-right: 1px solid #dfd0c0;
}}

/* Sidebar heading */

[data-testid="stSidebar"] h1 {{
    color: #654b3c;
    font-weight: 800;
}}

/* Main headings */

h1, h2, h3 {{
    color: #654b3c;
    font-weight: 800;
}}

/* Page title */

.hero-title {{
    color: #654b3c;
    font-size: 34px;
    font-weight: 800;
    line-height: 1.3;
}}

.hero-subtitle {{
    color: #75685e;
    font-size: 16px;
    margin-bottom: 20px;
}}

.eyebrow {{
    color: #987052;
    font-weight: 800;
    letter-spacing: 2px;
    font-size: 12px;
}}

/* Dashboard cards */

.metric-card {{
    background: rgba(255, 255, 255, 0.93);
    border: 1px solid #e7d8c8;
    border-left: 5px solid #a77b5a;
    border-radius: 17px;
    padding: 20px;
    min-height: 115px;
    box-shadow: 0 5px 18px rgba(75, 52, 35, 0.10);
}}

.metric-label {{
    color: #76685e;
    font-size: 15px;
    font-weight: 700;
}}

.metric-value {{
    color: #654b3c;
    font-size: 32px;
    font-weight: 800;
    margin-top: 8px;
}}

.metric-icon {{
    float: right;
    font-size: 25px;
}}

/* Information panel */

.info-panel {{
    background: rgba(255, 255, 255, 0.90);
    border: 1px solid #e7d8c8;
    border-radius: 17px;
    padding: 22px;
    box-shadow: 0 5px 18px rgba(75, 52, 35, 0.08);
}}

/* Child cards */

.child-card {{
    background: rgba(255, 255, 255, 0.93);
    border: 1px solid #e7d8c8;
    border-left: 5px solid #a77b5a;
    border-radius: 17px;
    padding: 19px;
    margin-bottom: 15px;
    box-shadow: 0 5px 18px rgba(75, 52, 35, 0.10);
}}

.child-name {{
    color: #654b3c;
    font-size: 20px;
    font-weight: 800;
    margin-bottom: 10px;
}}

.child-meta {{
    color: #75685e;
    font-size: 14px;
    line-height: 1.9;
}}

/* Forms */

[data-testid="stForm"] {{
    background: rgba(255, 255, 255, 0.90);
    padding: 22px;
    border: 1px solid #e7d8c8;
    border-radius: 17px;
}}

/* Tables */

[data-testid="stDataFrame"] {{
    background: rgba(255, 255, 255, 0.95);
    border: 1px solid #e7d8c8;
    border-radius: 15px;
    padding: 8px;
}}

/* Input boxes */

.stTextInput input,
.stNumberInput input,
.stDateInput input {{
    background: rgba(255, 255, 255, 0.97);
    border-radius: 10px;
}}

/* Buttons */

.stButton button,
.stFormSubmitButton button {{
    background: #987052;
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 800;
    padding: 10px 18px;
}}

.stButton button:hover,
.stFormSubmitButton button:hover {{
    background: #76533c;
    color: white;
}}

/* Dividers */

hr {{
    border-color: #dfcdbc;
}}

</style>
""", unsafe_allow_html=True)


# ==================================================
# SIDEBAR
# ==================================================

st.sidebar.markdown("# 🏡 Little Steps")

st.sidebar.caption(
    "Child Care & Adoption Record Management"
)

BASE_URL = st.sidebar.text_input(
    "Backend URL",
    value="https://child-care-and-adoption-record-mwq0.onrender.com"
).strip().rstrip("/")

page = st.sidebar.radio(
    "MAIN MENU",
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

st.sidebar.markdown("""
### 💚 Our Mission

Every child deserves love, care,
protection and a brighter future.
""")

st.sidebar.markdown("---")

st.sidebar.caption(
    "Developed using Python, FastAPI, Streamlit and SQLite"
)


# ==================================================
# API FUNCTIONS
# ==================================================

def show_api_error(response):

    try:
        detail = response.json().get(
            "detail",
            response.text
        )
    except ValueError:
        detail = response.text

    st.error(
        f"Request failed ({response.status_code}): {detail}"
    )


def api_get(path, params=None):

    try:
        response = requests.get(
            f"{BASE_URL}{path}",
            params=params,
            timeout=30
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException as error:

        st.error(
            "Unable to connect to the backend. "
            "Please check your backend URL."
        )

        with st.expander("Connection details"):
            st.code(str(error))

        return None


def add_child(child_data):

    try:
        response = requests.post(
            f"{BASE_URL}/children",
            json=child_data,
            timeout=30
        )

        if response.status_code in [200, 201]:

            st.success(
                "Child record added successfully!"
            )

            st.rerun()

        else:
            show_api_error(response)

    except requests.exceptions.RequestException as error:

        st.error(f"Backend connection error: {error}")


def update_child(child_id, child_data):

    try:
        response = requests.put(
            f"{BASE_URL}/children/{child_id}",
            json=child_data,
            timeout=30
        )

        if response.status_code == 200:

            st.success(
                "Child record updated successfully!"
            )

            st.rerun()

        else:
            show_api_error(response)

    except requests.exceptions.RequestException as error:

        st.error(f"Backend connection error: {error}")


def delete_child(child_id):

    try:
        response = requests.delete(
            f"{BASE_URL}/children/{child_id}",
            timeout=30
        )

        if response.status_code == 200:

            st.success(
                "Child record deleted successfully!"
            )

            st.rerun()

        else:
            show_api_error(response)

    except requests.exceptions.RequestException as error:

        st.error(f"Backend connection error: {error}")


def get_children():

    data = api_get("/children")

    if isinstance(data, list):
        return data

    return []


# ==================================================
# COMMON OPTIONS
# ==================================================

GENDER_OPTIONS = [
    "Male",
    "Female",
    "Other"
]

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


# ==================================================
# COMMON DESIGN FUNCTIONS
# ==================================================

def page_heading(title, subtitle):

    st.markdown(
        '<div class="eyebrow">LITTLE STEPS · CHILD CARE</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        f'<div class="hero-title">{title}</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        f'<div class="hero-subtitle">{subtitle}</div>',
        unsafe_allow_html=True
    )


def metric_card(label, value, icon):

    st.markdown(f"""
        <div class="metric-card">

            <span class="metric-icon">{icon}</span>

            <div class="metric-label">
                {label}
            </div>

            <div class="metric-value">
                {value}
            </div>

        </div>
    """, unsafe_allow_html=True)


def child_card(child):

    child_name = child.get("child_name", "Unnamed")
    child_id = child.get("id", "-")
    age = child.get("age", "-")
    gender = child.get("gender", "-")
    health = child.get("health_status", "-")
    education = child.get("education_status", "-")
    care_home = child.get("care_home_name", "-")
    care_status = child.get("care_status", "-")
    admission_date = child.get("admission_date", "-")

    st.markdown(f"""
        <div class="child-card">

            <div class="child-name">
                🧒 {child_name}
            </div>

            <div class="child-meta">

                <b>Record ID:</b> {child_id}<br>

                <b>Age:</b> {age} years<br>

                <b>Gender:</b> {gender}<br>

                <b>Health:</b> {health}<br>

                <b>Education:</b> {education}<br>

                <b>Care Home:</b> {care_home}<br>

                <b>Admission Date:</b> {admission_date}<br>

                <b>Care Status:</b> {care_status}

            </div>

        </div>
    """, unsafe_allow_html=True)


def make_payload(
    child_name,
    age,
    gender,
    health_status,
    education_status,
    care_home_name,
    admission_date,
    care_status
):

    return {
        "child_name": child_name.strip(),
        "age": int(age),
        "gender": gender,
        "health_status": health_status,
        "education_status": education_status,
        "care_home_name": care_home_name.strip(),
        "admission_date": admission_date.isoformat(),
        "care_status": care_status
    }


# ==================================================
# FETCH RECORDS
# ==================================================

children = get_children()


# ==================================================
# PAGE 1: DASHBOARD
# ==================================================

if page == "Dashboard":

    page_heading(
        "A Caring Place for Every Child 💚",
        "Manage child care records with care, safety and responsibility."
    )

    st.markdown("""
        <div class="info-panel">

            <div class="eyebrow">
                OUR PURPOSE
            </div>

            <h3>
                Care · Protection · Opportunity
            </h3>

            <p>
                Every child deserves a safe environment,
                proper education and a brighter future.
                This system helps organise and manage
                important child care records.
            </p>

        </div>
    """, unsafe_allow_html=True)

    st.markdown("")

    # Dashboard calculations

    total_children = len(children)

    in_care = sum(
        child.get("care_status") == "In Care"
        for child in children
    )

    under_review = sum(
        child.get("care_status") == "Under Review"
        for child in children
    )

    placed = sum(
        child.get("care_status") == "Placed"
        for child in children
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        metric_card(
            "Total Children",
            total_children,
            "👧"
        )

    with col2:
        metric_card(
            "Currently In Care",
            in_care,
            "🏡"
        )

    with col3:
        metric_card(
            "Under Review",
            under_review,
            "📝"
        )

    with col4:
        metric_card(
            "Placed",
            placed,
            "💚"
        )

    st.markdown("---")

    st.markdown(
        '<div class="section-heading">📊 Child Care Statistics</div>',
        unsafe_allow_html=True
    )

    if children:

        df = pd.DataFrame(children)

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("Care Status Distribution")

            status_data = (
                df["care_status"]
                .fillna("Not specified")
                .value_counts()
            )

            st.bar_chart(
                status_data,
                color="#a77b5a"
            )

        with col2:

            st.subheader("Gender Distribution")

            gender_data = (
                df["gender"]
                .fillna("Not specified")
                .value_counts()
            )

            st.bar_chart(
                gender_data,
                color="#77a58b"
            )

        st.markdown("---")

        st.markdown(
            '<div class="section-heading">🌼 Recent Child Records</div>',
            unsafe_allow_html=True
        )

        recent_children = list(reversed(children[-3:]))

        columns = st.columns(3)

        for index, child in enumerate(recent_children):

            with columns[index]:
                child_card(child)

    else:

        st.info(
            "No child records found. "
            "Please add a child record."
        )


# ==================================================
# PAGE 2: VIEW RECORDS
# ==================================================

elif page == "View Records":

    page_heading(
        "📋 Child Records",
        "View all child care records stored in the database."
    )

    if children:

        st.success(
            f"Total records available: {len(children)}"
        )

        search_text = st.text_input(
            "🔍 Quick search by child name or care home"
        )

        shown_children = [
            child for child in children
            if search_text.lower() in (
                str(child.get("child_name", "")) +
                str(child.get("care_home_name", ""))
            ).lower()
        ]

        if shown_children:

            columns = st.columns(2)

            for index, child in enumerate(shown_children):

                with columns[index % 2]:
                    child_card(child)

            with st.expander("View records in table format"):

                st.dataframe(
                    pd.DataFrame(shown_children),
                    width="stretch",
                    hide_index=True
                )

        else:

            st.warning("No matching records found.")

    else:

        st.info("No child records available.")


# ==================================================
# PAGE 3: SEARCH RECORDS
# ==================================================

elif page == "Search Records":

    page_heading(
        "🔍 Search Child Records",
        "Find child records using different filters."
    )

    with st.form("search_form"):

        col1, col2 = st.columns(2)

        with col1:

            child_name = st.text_input(
                "Child Name"
            )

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

            care_home_name = st.text_input(
                "Care Home Name"
            )

            education_status = st.selectbox(
                "Education Status",
                ["All"] + EDUCATION_OPTIONS
            )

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
            "🔎 Search Records",
            use_container_width=True
        )

    if search_button:

        if min_age > max_age:

            st.warning(
                "Minimum age cannot be greater than maximum age."
            )

        else:

            filters = {
                "child_name": child_name.strip() or None,
                "gender": gender if gender != "All" else None,
                "health_status": health_status if health_status != "All" else None,
                "education_status": education_status if education_status != "All" else None,
                "care_home_name": care_home_name.strip() or None,
                "care_status": care_status if care_status != "All" else None,
                "min_age": int(min_age),
                "max_age": int(max_age)
            }

            filters = {
                key: value
                for key, value in filters.items()
                if value is not None
            }

            results = api_get(
                "/children/filter",
                params=filters
            )

            if isinstance(results, list):

                if results:

                    st.success(
                        f"{len(results)} matching record(s) found."
                    )

                    for child in results:
                        child_card(child)

                else:

                    st.info("No matching records found.")


# ==================================================
# PAGE 4: ADD RECORD
# ==================================================

elif page == "Add Record":

    page_heading(
        "➕ Add Child Record",
        "Enter the child's information to create a new record."
    )

    with st.form(
        "add_form",
        clear_on_submit=True
    ):

        col1, col2 = st.columns(2)

        with col1:

            child_name = st.text_input(
                "Child Name *"
            )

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

            care_home_name = st.text_input(
                "Care Home Name *"
            )

            admission_date = st.date_input(
                "Admission Date",
                value=date.today()
            )

            care_status = st.selectbox(
                "Care Status",
                CARE_OPTIONS
            )

        submit = st.form_submit_button(
            "➕ Save Child Record",
            use_container_width=True
        )

    if submit:

        if not child_name.strip():

            st.warning("Please enter the child's name.")

        elif not care_home_name.strip():

            st.warning("Please enter the care home name.")

        else:

            child_data = make_payload(
                child_name,
                age,
                gender,
                health_status,
                education_status,
                care_home_name,
                admission_date,
                care_status
            )

            add_child(child_data)


# ==================================================
# PAGE 5: UPDATE RECORD
# ==================================================

elif page == "Update Record":

    page_heading(
        "✏️ Update Child Record",
        "Select a child and update the required information."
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

        st.info(
            f"Updating record for: {child['child_name']}"
        )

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
                    index=(
                        GENDER_OPTIONS.index(child["gender"])
                        if child["gender"] in GENDER_OPTIONS
                        else 0
                    )
                )

                health_status = st.selectbox(
                    "Health Status",
                    HEALTH_OPTIONS,
                    index=(
                        HEALTH_OPTIONS.index(child["health_status"])
                        if child["health_status"] in HEALTH_OPTIONS
                        else 0
                    )
                )

            with col2:

                education_status = st.selectbox(
                    "Education Status",
                    EDUCATION_OPTIONS,
                    index=(
                        EDUCATION_OPTIONS.index(child["education_status"])
                        if child["education_status"] in EDUCATION_OPTIONS
                        else 0
                    )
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
                    index=(
                        CARE_OPTIONS.index(child["care_status"])
                        if child["care_status"] in CARE_OPTIONS
                        else 0
                    )
                )

            update_button = st.form_submit_button(
                "💾 Update Record",
                use_container_width=True
            )

        if update_button:

            if not child_name.strip():

                st.warning("Child name cannot be empty.")

            elif not care_home_name.strip():

                st.warning("Care home name cannot be empty.")

            else:

                updated_data = make_payload(
                    child_name,
                    age,
                    gender,
                    health_status,
                    education_status,
                    care_home_name,
                    admission_date,
                    care_status
                )

                update_child(
                    child["id"],
                    updated_data
                )

    else:

        st.info("No records available to update.")


# ==================================================
# PAGE 6: DELETE RECORD
# ==================================================

elif page == "Delete Record":

    page_heading(
        "🗑️ Delete Child Record",
        "Select and confirm the child record you want to delete."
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

        st.markdown("### Selected Child Details")

        child_card(child)

        st.warning(
            "Deleting a record permanently removes it from the database."
        )

        confirm_delete = st.checkbox(
            "I confirm that I want to delete this record."
        )

        if st.button(
            "🗑️ Delete Record",
            disabled=not confirm_delete
        ):

            delete_child(child["id"])

    else:

        st.info("No records available to delete.")


# ==================================================
# FOOTER
# ==================================================

st.markdown("---")

st.markdown("""
<div style="
    text-align:center;
    padding:20px;
    background:rgba(255,255,255,0.80);
    border-radius:15px;
    color:#765f50;
">

    <h3 style="color:#654b3c;">
        🏡 Little Steps
    </h3>

    <b>Child Care and Adoption Record Management System</b>

    <br><br>

    Care • Protection • Education • A Brighter Future

    <br><br>

    <small>
        Developed using Python, FastAPI, Streamlit and SQLite
    </small>

</div>
""", unsafe_allow_html=True)
