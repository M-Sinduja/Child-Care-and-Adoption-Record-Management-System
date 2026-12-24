
import streamlit as st
import requests
import pandas as pd
from datetime import date
import html

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Child Care Management System",
    page_icon="🏡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# CUSTOM DESIGN
# --------------------------------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Nunito', sans-serif;
}

.stApp {
    background: linear-gradient(
        135deg,
        #f1faf6 0%,
        #f7fbff 55%,
        #fffaf2 100%
    );
}

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #e3f4eb,
        #f5faf6
    );
    border-right: 1px solid #d8e9df;
}

[data-testid="stSidebar"] h1 {
    color: #155e52;
    font-weight: 800;
}

.hero-title {
    color: #14584f;
    font-size: 34px;
    font-weight: 800;
    line-height: 1.2;
}

.hero-subtitle {
    color: #647b75;
    font-size: 16px;
    margin-bottom: 15px;
}

.eyebrow {
    color: #168477;
    font-weight: 800;
    letter-spacing: 1.5px;
    font-size: 12px;
}

.section-heading {
    color: #155e52;
    font-size: 23px;
    font-weight: 800;
}

.metric-card {
    background: white;
    border: 1px solid #e2eee8;
    border-left: 5px solid #20a18d;
    border-radius: 16px;
    padding: 20px;
    min-height: 115px;
    box-shadow: 0 7px 22px rgba(31,92,78,0.07);
}

.metric-label {
    color: #647b75;
    font-size: 15px;
    font-weight: 700;
}

.metric-value {
    color: #155e52;
    font-size: 32px;
    font-weight: 800;
    margin-top: 8px;
}

.metric-icon {
    float: right;
    font-size: 25px;
}

.info-panel {
    background: white;
    border: 1px solid #e2eee8;
    border-radius: 16px;
    padding: 20px;
    box-shadow: 0 5px 18px rgba(31,92,78,0.05);
}

.child-card {
    background: white;
    border: 1px solid #e2eee8;
    border-radius: 16px;
    padding: 18px;
    margin-bottom: 14px;
    box-shadow: 0 5px 18px rgba(31,92,78,0.06);
}

.child-name {
    color: #155e52;
    font-size: 19px;
    font-weight: 800;
}

.child-meta {
    color: #61746f;
    font-size: 14px;
    line-height: 1.8;
}

div.stButton > button,
div.stFormSubmitButton > button {
    background: linear-gradient(90deg, #168b7b, #20a18d);
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 800;
    padding: 10px 18px;
}

div.stButton > button:hover,
div.stFormSubmitButton > button:hover {
    background: #126f63;
    color: white;
}

hr {
    border-color: #dcebe4;
}
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SIDEBAR AND BACKEND CONNECTION
# --------------------------------------------------

st.sidebar.markdown("# 🏡 Little Steps")
st.sidebar.caption(
    "Child Care & Adoption Record Management"
)

BASE_URL = st.sidebar.text_input(
    "Backend URL",
    value=" https://child-care-and-adoption-record-mwq0.onrender.com"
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
st.sidebar.markdown(
    "🌱 **Every child deserves care, safety and a bright future.**"
)
st.sidebar.caption(
    "Python • FastAPI • Streamlit • SQLite"
)


# --------------------------------------------------
# API FUNCTIONS
# --------------------------------------------------

def show_api_error(response):
    try:
        detail = response.json().get("detail", response.text)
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
            timeout=20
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
            timeout=20
        )

        if response.status_code in [200, 201]:
            st.success("Child record added successfully!")
            st.rerun()
        else:
            show_api_error(response)

    except requests.exceptions.RequestException as error:
        st.error(f"Unable to connect to backend: {error}")


def update_child(child_id, child_data):
    try:
        response = requests.put(
            f"{BASE_URL}/children/{child_id}",
            json=child_data,
            timeout=20
        )

        if response.status_code == 200:
            st.success("Child record updated successfully!")
            st.rerun()
        else:
            show_api_error(response)

    except requests.exceptions.RequestException as error:
        st.error(f"Unable to connect to backend: {error}")


def delete_child(child_id):
    try:
        response = requests.delete(
            f"{BASE_URL}/children/{child_id}",
            timeout=20
        )

        if response.status_code == 200:
            st.success("Child record deleted successfully!")
            st.rerun()
        else:
            show_api_error(response)

    except requests.exceptions.RequestException as error:
        st.error(f"Unable to connect to backend: {error}")


def get_children():
    data = api_get("/children")

    if isinstance(data, list):
        return data

    return []


# --------------------------------------------------
# COMMON OPTIONS
# --------------------------------------------------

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


# --------------------------------------------------
# COMMON DESIGN FUNCTIONS
# --------------------------------------------------

def safe_text(value):
    return html.escape(
        str(value if value is not None else "")
    )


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
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
        </div>
    """, unsafe_allow_html=True)


def child_card(child):
    st.markdown(f"""
        <div class="child-card">
            <div class="child-name">
                🧒 {safe_text(child.get("child_name", "Unnamed"))}
            </div>

            <div class="child-meta">
                <b>Record ID:</b> {safe_text(child.get("id", "-"))}<br>

                <b>Age:</b> {safe_text(child.get("age", "-"))} years<br>

                <b>Gender:</b> {safe_text(child.get("gender", "-"))}<br>

                <b>Care Home:</b> {safe_text(child.get("care_home_name", "-"))}<br>

                <b>Health:</b> {safe_text(child.get("health_status", "-"))}<br>

                <b>Education:</b> {safe_text(child.get("education_status", "-"))}<br>

                <b>Care Status:</b> {safe_text(child.get("care_status", "-"))}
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


# --------------------------------------------------
# GET CHILD RECORDS
# --------------------------------------------------

children = get_children()


# ==================================================
# PAGE 1: DASHBOARD
# ==================================================

if page == "Dashboard":

    left, right = st.columns([1.35, 1])

    with left:

        page_heading(
            "A Caring Place for Every Child 💚",
            "A simple and welcoming space to manage child care and adoption records."
        )

        st.markdown("""
            <div class="info-panel">
                <div class="eyebrow">OUR PURPOSE</div>

                <h3 style="color:#155e52;">
                    Care · Protection · Opportunity
                </h3>

                <p style="color:#61746f;">
                    Keep important child care information organised,
                    support timely follow-up and make every record
                    easier to manage.
                </p>
            </div>
        """, unsafe_allow_html=True)

    with right:

        # Keep the generated banner image in:
        # assets/childcare_banner.png

        try:
            st.image(
                "assets/childcare_banner.png",
                use_container_width=True
            )
        except Exception:
            st.info(
                "Place the childcare banner image inside the assets folder."
            )

    st.markdown("")

    # Calculate dashboard statistics from backend records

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
        '<div class="section-heading">📊 Child Care Overview</div>',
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
                color="#20a18d"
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
                color="#75a9d5"
            )

        st.markdown("---")

        st.markdown(
            '<div class="section-heading">🌼 Recent Child Records</div>',
            unsafe_allow_html=True
        )

        recent_children = list(reversed(children[-3:]))

        cols = st.columns(3)

        for index, child in enumerate(recent_children):

            with cols[index]:
                child_card(child)

    else:

        st.info(
            "No child records available. "
            "Use Add Record to create your first record."
        )


# ==================================================
# PAGE 2: VIEW RECORDS
# ==================================================

elif page == "View Records":

    page_heading(
        "📋 Child Records",
        "View the child care information stored in your database."
    )

    if children:

        st.caption(f"Total records: {len(children)}")

        search_text = st.text_input(
            "Quick search by child name or care home"
        )

        shown_children = [
            child for child in children
            if search_text.lower() in (
                str(child.get("child_name", "")) +
                str(child.get("care_home_name", ""))
            ).lower()
        ]

        if shown_children:

            cols = st.columns(2)

            for index, child in enumerate(shown_children):

                with cols[index % 2]:
                    child_card(child)

            with st.expander("View all records in table format"):

                st.dataframe(
                    pd.DataFrame(shown_children),
                    width="stretch",
                    hide_index=True
                )

        else:

            st.warning("No matching records found.")

    else:

        st.info("No child records found.")


# ==================================================
# PAGE 3: SEARCH RECORDS
# ==================================================

elif page == "Search Records":

    page_heading(
        "🔍 Find a Child Record",
        "Use the filters below to find the record you need."
    )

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

            care_home_name = st.text_input("Care Home Name")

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

            if isinstance(results, list) and results:

                st.success(
                    f"{len(results)} matching record(s) found."
                )

                for child in results:
                    child_card(child)

            elif results == []:

                st.info("No matching records found.")


# ==================================================
# PAGE 4: ADD RECORD
# ==================================================

elif page == "Add Record":

    page_heading(
        "➕ Add a Child Record",
        "Enter the child's details carefully and save them."
    )

    with st.form("add_form", clear_on_submit=True):

        col1, col2 = st.columns(2)

        with col1:

            child_name = st.text_input("Child Name *")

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

            care_home_name = st.text_input("Care Home Name *")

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
        "Select an existing record and change the required details."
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
        "Verify the selected record before deleting it."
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


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("---")

st.markdown("""
<div style="
    text-align:center;
    padding:15px;
    color:#71847e;
">
    <b style="color:#155e52;">
        Little Steps · Child Care & Adoption Record Management
    </b>
    <br>
    Developed using Python, FastAPI, Streamlit and SQLite
    <br>
    <span style="font-size:13px;">
        Care · Protection · A Brighter Future
    </span>
</div>
""", unsafe_allow_html=True)
