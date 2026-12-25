import streamlit as st
import requests
import pandas as pd
import html
import base64
from pathlib import Path
from datetime import date

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Little Steps | Child Care Management",
    page_icon="🏡",
    layout="wide"
)

# --------------------------------------------------
# BACKGROUND IMAGE
# --------------------------------------------------

# --------------------------------------------------
# BACKGROUND IMAGE
# --------------------------------------------------

def set_background(image_path):

    with open(image_path, "rb") as image:
        encoded = base64.b64encode(image.read()).decode()

    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("data:image/png;base64,{encoded}");
            background-size: cover;
            background-position: center;
            background-attachment: fixed;
            background-repeat: no-repeat;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )


# Get image from the same folder as app.py
IMAGE_PATH = Path(__file__).parent / "childcare_background.png"

if IMAGE_PATH.exists():
    set_background(IMAGE_PATH)
else:
    st.warning("Background image not found!")


# --------------------------------------------------
# DESIGN AND CSS
# --------------------------------------------------

st.markdown("""
<style>

/* SIDEBAR DESIGN */

[data-testid="stSidebar"] {
    background: #e4f3e9;
    border-right: 2px solid #d0e6d7;
}

[data-testid="stSidebar"] [data-testid="stVerticalBlock"] {
    gap: 0.4rem !important;
    justify-content: flex-start !important;
}

[data-testid="stSidebar"] .stMarkdown {
    margin-bottom: 0 !important;
}

[data-testid="stSidebar"] hr {
    margin: 6px 0 !important;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #08766d;
    margin-top: 3px !important;
    margin-bottom: 5px !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] {
    margin-top: 0 !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] > div {
    gap: 3px !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    padding: 2px 0 !important;
}

/* SIDEBAR BRAND */

.sidebar-brand {
    text-align: center;
    padding: 5px 0 !important;
}

.sidebar-brand .brand-icon {
    font-size: 48px;
    line-height: 1.1;
}

.sidebar-brand h1 {
    font-size: 27px !important;
    margin: 5px 0 !important;
}

.sidebar-brand p {
    font-size: 14px;
    line-height: 1.4;
    margin: 3px 0 !important;
}

/* SIDEBAR FOOTER */

.sidebar-footer {
    text-align: center;
    padding: 5px 0 !important;
}

.sidebar-footer h3 {
    font-size: 18px !important;
}

.sidebar-footer p {
    margin: 5px 0 !important;
}

/* REDUCE TOP EMPTY SPACE */

.block-container {
    padding-top: 1.2rem;
    padding-bottom: 1rem;
}
/* MAIN TITLE */

.main-title {
    display: block;
    color: #08766d;
    font-size: 30px;
    font-weight: 800;
    line-height: 1.6;
    padding: 8px 5px;
    margin: 0;
    width: 100%;
    white-space: normal;
    overflow: visible;
}
.subtitle {
    color: #526b65;
    font-size: 16px;
}

/* HERO CARD */

/* HERO CARD */

.hero-card {
    background: rgba(255,255,255,0.88);
    border-radius: 18px;
    padding: 20px 25px;
    border-left: 6px solid #13877c;
    margin: 15px 0 25px 0;
    box-shadow: 0 4px 15px rgba(0,0,0,0.06);
}

.hero-card h2 {
    color: #08766d;
    font-size: 26px;
    font-weight: 700;
    margin-top: 0;
    margin-bottom: 2px;
    line-height: 1.2;
}

.hero-card p {
    color: #365c55;
    font-size: 16px;
    margin-top: 0;
    margin-bottom: 2px;
    line-height: 1.3;
}

.hero-card h6 {
    color: #08766d;
    font-size: 14px;
    margin-top: 2px;
    margin-bottom: 0;
    line-height: 1.2;
}

/* DASHBOARD METRIC CARDS */


/* DASHBOARD METRIC CARDS */

.metric-card {
    background: rgba(255,255,255,0.96);
    border-radius: 17px;
    padding: 16px;
    min-height: 190px;
    box-shadow: 0 4px 14px rgba(0,0,0,0.08);
    border-bottom: 5px solid #159b8e;
    text-align: left;
}

.metric-card h4 {
    color: #475569;
    font-size: 14px;
    margin: 8px 0;
}

.metric-card h1 {
    color: #08766d;
    font-size: 32px;
    margin: 8px 0 0 0;
}

.metric-card p {
    font-size: 28px;
    margin: 0;
    line-height: 1.2;
}


/* SECTION CARD */

.section-card {
    background: rgba(255,255,255,0.94);
    border-radius: 18px;
    padding: 20px;
    margin-top: 15px;
    box-shadow: 0 4px 14px rgba(0,0,0,0.06);
}

/* CHILD RECORD CARDS */

.child-card {
    background: #ffffff;
    padding: 17px;
    border-radius: 15px;
    border: 1px solid #e3eee7;
    box-shadow: 0 3px 10px rgba(0,0,0,0.06);
    margin-bottom: 12px;
}

.child-card h4 {
    color: #08766d;
    margin-bottom: 8px;
}

.child-card p {
    color: #465b55;
    margin: 4px 0;
}

/* BUTTONS */

.stButton button,
.stFormSubmitButton button {
    background-color: #087e73;
    color: white;
    border-radius: 9px;
    border: none;
    font-weight: 600;
}

.stButton button:hover,
.stFormSubmitButton button:hover {
    background-color: #05645c;
    color: white;
}

h1, h2, h3 {
    color: #174f49;
}

[data-testid="stMetric"] {
    background: white;
    padding: 15px;
    border-radius: 12px;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.markdown(
    """
    <div class="sidebar-brand">
        <div class="brand-icon">🏡</div>
        <h1>Little Steps</h1>
        <p>
            Child Care & Adoption Record Management
        </p>
        <p>
           Care • Hope • New Beginnings
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

st.sidebar.markdown("---")

BASE_URL = "https://child-care-and-adoption-record-ut16.onrender.com"

st.sidebar.markdown("### ▦ MAIN MENU")

menu_options = {
    "🏡 Dashboard": "Dashboard",
    "📋 View Records": "View Records",
    "🔍 Search Records": "Search Records",
    "➕ Add Record": "Add Record",
    "✏️ Update Record": "Update Record",
    "🗑️ Delete Record": "Delete Record"
}

selected_menu = st.sidebar.selectbox(
    "Select Menu",
    list(menu_options.keys()),
    label_visibility="collapsed"
)

page = menu_options[selected_menu]

st.sidebar.markdown("---")

st.sidebar.markdown(
    """
    <div class="sidebar-footer">
        <h3>❤️ Every child deserves</h3>
        <p style="color:#315d55;font-weight:600;">
            care, safety and a bright future.
        </p>
        <div style="font-size:35px;">👧🏻 👦🏻 🧒🏻</div>
        <p style="font-size:12px;color:#08766d;">
            Python • FastAPI • Streamlit • SQLite
        </p>
    </div>
    """,
    unsafe_allow_html=True
)


# --------------------------------------------------
# API FUNCTIONS
# --------------------------------------------------

def get_children():
    try:
        response = requests.get(
            f"{BASE_URL}/children",
            timeout=30
        )

        if response.status_code == 200:
            return response.json()

        st.error(f"Unable to get records: {response.text}")
        return []

    except requests.exceptions.RequestException:
        st.error("Backend connection failed. Please check your backend URL.")
        return []


def search_children(filters):
    try:
        response = requests.get(
            f"{BASE_URL}/children/filter",
            params=filters,
            timeout=30
        )

        if response.status_code == 200:
            return response.json()

        st.error(response.text)
        return []

    except requests.exceptions.RequestException:
        st.error("Unable to connect to backend.")
        return []


def add_child(data):
    try:
        response = requests.post(
            f"{BASE_URL}/children",
            json=data,
            timeout=30
        )

        if response.status_code == 201:
            st.success("Child record added successfully!")
            st.rerun()
        else:
            st.error(response.text)

    except requests.exceptions.RequestException:
        st.error("Unable to connect to backend.")


def update_child(child_id, data):
    try:
        response = requests.put(
            f"{BASE_URL}/children/{child_id}",
            json=data,
            timeout=30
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
            timeout=30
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
# FETCH RECORDS
# --------------------------------------------------

children = get_children()


# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------

if page == "Dashboard":

    st.markdown(
    '<div class="main-title">🌈 WELCOME TO LITTLE STEPS 🏡</div>',
    unsafe_allow_html=True
)
    st.markdown(
        '<p class="subtitle">A smarter way to organise child care information and support effective record management.</p>',
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="hero-card">
            <h2>Every Child Deserves a Safe Place to Grow</h2>
            <p>
                Manage children's personal details, health information, educational progress, care status, and adoption records — all through one simple and organised platform.
            </p>
            <h6>💚 Better Records. Thoughtful Care. Brighter Futures.</h6>
        </div>
        """,
        unsafe_allow_html=True
    )

    total = len(children)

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

    col1, col2, col3, col4 = st.columns(
        [1, 1, 1, 1],
        gap="small"
    )

    metrics = [
        (col1, "👦🏻 👧🏻", "Total Children", total),
        (col2, "🏡", "Currently In Care", in_care),
        (col3, "📋", "Under Review", under_review),
        (col4, "💚", "Placed", placed)
    ]

    for col, emoji, label, value in metrics:
        with col:
            st.markdown(
                f"""
                <div class="metric-card">
                    <p>{emoji}</p>
                    <h4>{label}</h4>
                    <h1>{value}</h1>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.markdown(
        '<h2 style="margin-top:30px;">📊 Child Care Overview</h2>',
        unsafe_allow_html=True
    )

    if children:

        df = pd.DataFrame(children)

        col1, col2 = st.columns(2)

        with col1:

            st.markdown(
                '<div class="section-card"><h3>👥 Care Status Distribution</h3></div>',
                unsafe_allow_html=True
            )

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
                color="#159b8e"
            )

        with col2:

            st.markdown(
                '<div class="section-card"><h3>⚥ Gender Distribution</h3></div>',
                unsafe_allow_html=True
            )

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
                color="#ed7b9c"
            )

        st.markdown(
            '<h2 style="margin-top:25px;">⭐ Recent Child Records</h2>',
            unsafe_allow_html=True
        )

        recent_children = children[-3::-1][::-1]

        cols = st.columns(3)

        for index, child in enumerate(recent_children):

            with cols[index]:

                name = html.escape(
                    str(child.get("child_name", ""))
                )

                gender = str(child.get("gender", ""))
                safe_gender = html.escape(gender)

                status = html.escape(
                    str(child.get("care_status", ""))
                )

                age = child.get("age", "")

                if gender == "Male":
                    emoji = "👦🏻"
                elif gender == "Female":
                    emoji = "👧🏻"
                else:
                    emoji = "🧒🏻"

                st.markdown(
                    f"""
                    <div class="child-card">
                        <h4>{emoji} {name}</h4>
                        <p>Age: {age} • {safe_gender}</p>
                        <p>Status: {status}</p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

    else:
        st.info("No child records available.")


# --------------------------------------------------
# VIEW RECORDS
# --------------------------------------------------

elif page == "View Records":

    st.markdown(
        '<p class="main-title">📋 Child Records</p>',
        unsafe_allow_html=True
    )

    if children:

        st.success(f"Total records: {len(children)}")

        st.dataframe(
            pd.DataFrame(children),
            width="stretch",
            hide_index=True
        )

    else:
        st.info("No child records found.")


# --------------------------------------------------
# SEARCH RECORDS
# --------------------------------------------------

elif page == "Search Records":

    st.markdown(
        '<p class="main-title">🔍 Search Child Records</p>',
        unsafe_allow_html=True
    )

    with st.form("search_form"):

        col1, col2 = st.columns(2)

        with col1:

            child_name = st.text_input("Child Name")

            gender = st.selectbox(
                "Gender",
                ["All"] + GENDER_OPTIONS
            )

            health = st.selectbox(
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

            education = st.selectbox(
                "Education Status",
                ["All"] + EDUCATION_OPTIONS
            )

            home = st.text_input("Care Home Name")

            care = st.selectbox(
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

            st.warning(
                "Minimum age cannot be greater than maximum age."
            )

        else:

            filters = {
                "child_name": child_name,
                "gender": gender if gender != "All" else None,
                "health_status": health if health != "All" else None,
                "education_status": education if education != "All" else None,
                "care_home_name": home,
                "care_status": care if care != "All" else None,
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

                st.success(
                    f"{len(results)} record(s) found."
                )

                st.dataframe(
                    pd.DataFrame(results),
                    width="stretch",
                    hide_index=True
                )

            else:
                st.warning("No matching records found.")


# --------------------------------------------------
# ADD RECORD
# --------------------------------------------------

elif page == "Add Record":

    st.markdown(
        '<p class="main-title">➕ Add Child Record</p>',
        unsafe_allow_html=True
    )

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

            health = st.selectbox(
                "Health Status",
                HEALTH_OPTIONS
            )

        with col2:

            education = st.selectbox(
                "Education Status",
                EDUCATION_OPTIONS
            )

            home = st.text_input("Care Home Name")

            admission_date = st.date_input(
                "Admission Date",
                value=date.today()
            )

            care = st.selectbox(
                "Care Status",
                CARE_OPTIONS
            )

        submit = st.form_submit_button(
            "➕ Add Child Record"
        )

    if submit:

        if not child_name.strip() or not home.strip():

            st.warning(
                "Please enter the child name and care home name."
            )

        else:

            data = {
                "child_name": child_name.strip(),
                "age": age,
                "gender": gender,
                "health_status": health,
                "education_status": education,
                "care_home_name": home.strip(),
                "admission_date": admission_date.isoformat(),
                "care_status": care
            }

            add_child(data)


# --------------------------------------------------
# UPDATE RECORD
# --------------------------------------------------

elif page == "Update Record":

    st.markdown(
        '<p class="main-title">✏️ Update Child Record</p>',
        unsafe_allow_html=True
    )

    if children:

        options = {
            f'{child["child_name"]} (ID: {child["id"]})': child
            for child in children
        }

        selected = st.selectbox(
            "Select Child Record",
            list(options.keys())
        )

        child = options[selected]

        with st.form("update_form"):

            col1, col2 = st.columns(2)

            with col1:

                name = st.text_input(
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

                health = st.selectbox(
                    "Health Status",
                    HEALTH_OPTIONS,
                    index=HEALTH_OPTIONS.index(child["health_status"])
                    if child["health_status"] in HEALTH_OPTIONS else 0
                )

            with col2:

                education = st.selectbox(
                    "Education Status",
                    EDUCATION_OPTIONS,
                    index=EDUCATION_OPTIONS.index(child["education_status"])
                    if child["education_status"] in EDUCATION_OPTIONS else 0
                )

                home = st.text_input(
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

                care = st.selectbox(
                    "Care Status",
                    CARE_OPTIONS,
                    index=CARE_OPTIONS.index(child["care_status"])
                    if child["care_status"] in CARE_OPTIONS else 0
                )

            update_button = st.form_submit_button(
                "💾 Update Record"
            )

        if update_button:

            if not name.strip() or not home.strip():

                st.warning(
                    "Child name and care home name cannot be empty."
                )

            else:

                data = {
                    "child_name": name.strip(),
                    "age": age,
                    "gender": gender,
                    "health_status": health,
                    "education_status": education,
                    "care_home_name": home.strip(),
                    "admission_date": admission_date.isoformat(),
                    "care_status": care
                }

                update_child(child["id"], data)

    else:
        st.info("No records available to update.")


# --------------------------------------------------
# DELETE RECORD
# --------------------------------------------------

elif page == "Delete Record":

    st.markdown(
        '<p class="main-title">🗑️ Delete Child Record</p>',
        unsafe_allow_html=True
    )

    if children:

        options = {
            f'{child["child_name"]} (ID: {child["id"]})': child
            for child in children
        }

        selected = st.selectbox(
            "Select Child Record to Delete",
            list(options.keys())
        )

        child = options[selected]

        st.warning(
            f"You selected {child['child_name']}'s record. "
            "Deleting it will permanently remove it."
        )

        confirm = st.checkbox(
            "I confirm that I want to delete this record."
        )

        if st.button("🗑️ Delete Record"):

            if confirm:
                delete_child(child["id"])
            else:
                st.warning(
                    "Please confirm before deleting."
                )

    else:
        st.info("No records available to delete.")


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

