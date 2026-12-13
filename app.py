import os
import joblib
import pandas as pd
import streamlit as st

# --------------------------------
# 1. Page Configuration
# --------------------------------

st.set_page_config(
    page_title="EduMetric | Student Performance Prediction",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------
# 2. Custom SaaS CSS Styling
# --------------------------------

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    /* Base App Background & Typography */
    .stApp {
        background-color: #F8FAFC;
        color: #0F172A;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
    }

    .stApp p, .stApp li, .stApp label, .stApp input, .stApp button {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
    }

    /* Hide default Streamlit menu and footer */
    #MainMenu { visibility: hidden; }
    footer { visibility: hidden; }
    header[data-testid="stHeader"] {
        background-color: transparent;
    }

    .block-container {
        max-width: 1180px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    /* Sidebar Styling */
    section[data-testid="stSidebar"] {
        background-color: #FFFFFF !important;
        border-right: 1px solid #E2E8F0 !important;
    }

    section[data-testid="stSidebar"] > div {
        padding-top: 1.5rem;
    }

    .sidebar-brand {
        display: flex;
        align-items: center;
        gap: 0.75rem;
        padding: 0 0.25rem 1.25rem 0.25rem;
        margin-bottom: 1.25rem;
        border-bottom: 1px solid #E2E8F0;
    }

    .sidebar-logo {
        width: 38px;
        height: 38px;
        border-radius: 9px;
        background-color: #EFF6FF;
        border: 1px solid #BFDBFE;
        display: flex;
        align-items: center;
        justify-content: center;
        color: #2563EB;
        flex-shrink: 0;
    }

    .sidebar-brand-text {
        display: flex;
        flex-direction: column;
        line-height: 1.2;
    }

    .sidebar-brand-name {
        font-size: 1.05rem;
        font-weight: 700;
        color: #0F172A;
        letter-spacing: -0.01em;
    }

    .sidebar-brand-sub {
        font-size: 0.75rem;
        font-weight: 500;
        color: #475569;
    }

    .sidebar-nav-label {
        font-size: 0.72rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        color: #475569;
        margin: 0.5rem 0 0.65rem 0.25rem;
    }

    /* Sidebar Navigation Buttons */
    section[data-testid="stSidebar"] .stButton {
        margin-bottom: 0.35rem;
    }

    section[data-testid="stSidebar"] .stButton > button[kind="primary"],
    section[data-testid="stSidebar"] .stButton > button[data-testid="baseButton-primary"],
    section[data-testid="stSidebar"] .stButton > button[data-testid="stBaseButton-primary"] {
        background-color: #EFF6FF !important;
        color: #1D4ED8 !important;
        border: 1px solid #BFDBFE !important;
        border-left: 3px solid #2563EB !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
        justify-content: flex-start !important;
        padding: 0.6rem 0.85rem !important;
        box-shadow: none !important;
    }

    section[data-testid="stSidebar"] .stButton > button[kind="secondary"],
    section[data-testid="stSidebar"] .stButton > button[data-testid="baseButton-secondary"],
    section[data-testid="stSidebar"] .stButton > button[data-testid="stBaseButton-secondary"] {
        background-color: transparent !important;
        color: #1E293B !important;
        border: 1px solid transparent !important;
        border-radius: 8px !important;
        font-weight: 500 !important;
        justify-content: flex-start !important;
        padding: 0.6rem 0.85rem !important;
        box-shadow: none !important;
    }

    section[data-testid="stSidebar"] .stButton > button[kind="secondary"]:hover,
    section[data-testid="stSidebar"] .stButton > button[data-testid="baseButton-secondary"]:hover,
    section[data-testid="stSidebar"] .stButton > button[data-testid="stBaseButton-secondary"]:hover {
        background-color: #F1F5F9 !important;
        color: #0F172A !important;
        border-color: #E2E8F0 !important;
    }

    .sidebar-footer-card {
        margin-top: 2rem;
        padding: 0.9rem 1rem;
        background-color: #F8FAFC;
        border: 1px solid #E2E8F0;
        border-radius: 10px;
    }

    .sidebar-footer-title {
        font-size: 0.78rem;
        font-weight: 600;
        color: #0F172A;
        margin-bottom: 0.25rem;
    }

    .sidebar-footer-text {
        font-size: 0.76rem;
        color: #475569;
        line-height: 1.45;
        margin: 0;
    }

    /* Main Page Header */
    .page-header {
        margin-bottom: 1.5rem;
    }

    .page-badge {
        display: inline-block;
        font-size: 0.75rem;
        font-weight: 600;
        color: #1D4ED8;
        background-color: #EFF6FF;
        border: 1px solid #BFDBFE;
        border-radius: 999px;
        padding: 0.22rem 0.7rem;
        margin-bottom: 0.6rem;
    }

    .page-title {
        font-size: 1.75rem;
        font-weight: 700;
        color: #0F172A;
        margin: 0 0 0.35rem 0;
        letter-spacing: -0.02em;
    }

    .page-subtitle {
        font-size: 0.96rem;
        color: #334155;
        margin: 0;
        line-height: 1.5;
    }

    /* Summary KPI Cards */
    .kpi-card {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 12px;
        padding: 1.15rem 1.25rem;
        box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04);
        height: 100%;
    }

    .kpi-label {
        font-size: 0.78rem;
        font-weight: 600;
        color: #475569;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        margin-bottom: 0.4rem;
    }

    .kpi-value {
        font-size: 1.35rem;
        font-weight: 700;
        color: #0F172A;
        margin-bottom: 0.2rem;
    }

    .kpi-meta {
        font-size: 0.8rem;
        color: #334155;
    }

    /* Form Container */
    div[data-testid="stForm"] {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 12px;
        padding: 1.75rem 1.75rem 1.5rem 1.75rem;
        box-shadow: 0 2px 6px rgba(15, 23, 42, 0.04);
        margin-top: 1.25rem;
    }

    /* Form Section Headers */
    .form-section-header {
        margin-top: 0.5rem;
        margin-bottom: 1rem;
        padding-bottom: 0.65rem;
        border-bottom: 1px solid #E2E8F0;
    }

    .form-section-header.spaced {
        margin-top: 1.75rem;
    }

    .form-section-title {
        font-size: 1.05rem;
        font-weight: 600;
        color: #0F172A;
        margin: 0 0 0.2rem 0;
    }

    .form-section-desc {
        font-size: 0.84rem;
        color: #475569;
        margin: 0;
    }

    /* Widget Labels */
    div[data-testid="stWidgetLabel"] label,
    div[data-testid="stWidgetLabel"] p {
        color: #1E293B !important;
        font-weight: 500 !important;
        font-size: 0.875rem !important;
        margin-bottom: 0.3rem !important;
    }

    /* Spacing between columns/widgets inside form */
    div[data-testid="stForm"] div[data-testid="stVerticalBlock"] > div {
        gap: 0.75rem;
    }

    /* Select Boxes: Transparent / Clean White Background & Dark Readable Text */
    div[data-baseweb="select"] > div {
        background-color: transparent !important;
        background: transparent !important;
        border: 1px solid #CBD5E1 !important;
        border-radius: 8px !important;
        min-height: 42px !important;
        color: #0F172A !important;
        box-shadow: none !important;
        transition: border-color 0.15s ease, box-shadow 0.15s ease;
    }

    div[data-baseweb="select"] > div:hover {
        border-color: #94A3B8 !important;
    }

    div[data-baseweb="select"] > div:focus-within {
        background-color: transparent !important;
        border-color: #2563EB !important;
        box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.12) !important;
    }

    div[data-baseweb="select"] span,
    div[data-baseweb="select"] input,
    div[data-baseweb="select"] div {
        color: #0F172A !important;
        background-color: transparent !important;
    }

    div[data-baseweb="select"] svg {
        fill: #1E293B !important;
        color: #1E293B !important;
    }

    /* Selectbox Dropdown Menu */
    div[data-baseweb="popover"],
    ul[data-baseweb="menu"],
    div[role="listbox"] {
        background-color: #FFFFFF !important;
        border: 1px solid #CBD5E1 !important;
        border-radius: 8px !important;
        box-shadow: 0 8px 20px rgba(15, 23, 42, 0.1) !important;
    }

    ul[data-baseweb="menu"] li,
    div[role="option"] {
        color: #0F172A !important;
        background-color: #FFFFFF !important;
        font-size: 0.9rem !important;
    }

    ul[data-baseweb="menu"] li:hover,
    div[role="option"]:hover {
        background-color: #EFF6FF !important;
        color: #1D4ED8 !important;
    }

    /* Numerical Inputs & +/- Stepper Buttons */
    div[data-testid="stNumberInput"] > div {
        background-color: #FFFFFF !important;
        border: 1px solid #CBD5E1 !important;
        border-radius: 8px !important;
        min-height: 42px !important;
        overflow: hidden;
        transition: border-color 0.15s ease, box-shadow 0.15s ease;
    }

    div[data-testid="stNumberInput"] > div:hover {
        border-color: #94A3B8 !important;
    }

    div[data-testid="stNumberInput"] > div:focus-within {
        border-color: #2563EB !important;
        box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.12) !important;
    }

    div[data-testid="stNumberInput"] input {
        background-color: #FFFFFF !important;
        color: #0F172A !important;
        font-weight: 500 !important;
        font-size: 0.92rem !important;
        height: 40px !important;
    }

    div[data-testid="stNumberInput"] button {
        background-color: #F8FAFC !important;
        color: #1E293B !important;
        border-left: 1px solid #E2E8F0 !important;
        width: 36px !important;
        height: 40px !important;
        transition: background-color 0.15s ease, color 0.15s ease;
    }

    div[data-testid="stNumberInput"] button:hover {
        background-color: #EFF6FF !important;
        color: #2563EB !important;
    }

    div[data-testid="stNumberInput"] button svg {
        fill: currentColor !important;
        color: currentColor !important;
    }

    /* Form Submit Button */
    div[data-testid="stFormSubmitButton"] > button {
        background-color: #2563EB !important;
        color: #FFFFFF !important;
        border: 1px solid #1D4ED8 !important;
        border-radius: 8px !important;
        padding: 0.7rem 1.5rem !important;
        font-weight: 600 !important;
        font-size: 0.95rem !important;
        margin-top: 1.25rem !important;
        box-shadow: 0 1px 2px rgba(15, 23, 42, 0.08) !important;
        transition: background-color 0.15s ease, box-shadow 0.15s ease !important;
    }

    div[data-testid="stFormSubmitButton"] > button:hover {
        background-color: #1D4ED8 !important;
        box-shadow: 0 4px 12px rgba(37, 99, 235, 0.22) !important;
    }

    /* Prediction Result Cards */
    .results-section {
        margin-top: 1.75rem;
    }

    .results-header {
        font-size: 1.15rem;
        font-weight: 700;
        color: #0F172A;
        margin-bottom: 0.9rem;
    }

    .result-card {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 12px;
        padding: 1.4rem 1.5rem;
        box-shadow: 0 2px 6px rgba(15, 23, 42, 0.04);
        height: 100%;
    }

    .result-card-marks {
        border-top: 3px solid #2563EB;
    }

    .result-card-pass {
        border-top: 3px solid #16A34A;
        background-color: #FFFFFF;
    }

    .result-card-fail {
        border-top: 3px solid #DC2626;
        background-color: #FFFFFF;
    }

    .result-card-label {
        font-size: 0.8rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        color: #475569;
        margin-bottom: 0.5rem;
    }

    .result-marks-value {
        font-size: 2rem;
        font-weight: 700;
        color: #0F172A;
        line-height: 1.15;
    }

    .result-marks-sub {
        font-size: 0.85rem;
        color: #475569;
        margin-top: 0.45rem;
    }

    .status-pill-pass {
        display: inline-flex;
        align-items: center;
        gap: 0.45rem;
        padding: 0.4rem 0.9rem;
        border-radius: 999px;
        background-color: #DCFCE7;
        color: #15803D;
        font-size: 1.05rem;
        font-weight: 700;
        border: 1px solid #BBF7D0;
    }

    .status-pill-fail {
        display: inline-flex;
        align-items: center;
        gap: 0.45rem;
        padding: 0.4rem 0.9rem;
        border-radius: 999px;
        background-color: #FEE2E2;
        color: #B91C1C;
        font-size: 1.05rem;
        font-weight: 700;
        border: 1px solid #FECACA;
    }

    .result-note {
        margin-top: 1rem;
        padding: 0.85rem 1.1rem;
        background-color: #F1F5F9;
        border: 1px solid #E2E8F0;
        border-radius: 8px;
        font-size: 0.85rem;
        color: #334155;
    }

    /* Info Card for Secondary Views */
    .info-panel {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 12px;
        padding: 1.4rem 1.5rem;
        box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04);
        margin-bottom: 1.25rem;
    }

    .info-panel h3 {
        font-size: 1.05rem;
        font-weight: 600;
        color: #0F172A;
        margin: 0 0 0.5rem 0;
    }

    .info-panel p, .info-panel li {
        font-size: 0.9rem;
        color: #334155;
        line-height: 1.6;
    }

    hr {
        border-color: #E2E8F0 !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# --------------------------------
# 3. Load Saved Models and Dataset
# --------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


@st.cache_resource
def load_models():
    reg = joblib.load(os.path.join(BASE_DIR, "regression_model.pkl"))
    clf = joblib.load(os.path.join(BASE_DIR, "classification_model.pkl"))
    cols = joblib.load(os.path.join(BASE_DIR, "feature_columns.pkl"))
    return reg, clf, cols


@st.cache_data
def load_dataset():
    return pd.read_csv(os.path.join(BASE_DIR, "student-mat.csv"), sep=";")


reg_model, class_model, feature_columns = load_models()
data = load_dataset()

# --------------------------------
# 4. Prediction Function
# --------------------------------

def predict_student(input_values):

    input_columns = [
        col for col in data.columns if col != "G3"
    ]

    input_data = dict(zip(input_columns, input_values))

    student = pd.DataFrame([input_data])

    # Convert categorical data into numerical data
    student = pd.get_dummies(
        student,
        drop_first=True,
        dtype=int
    )

    # Match training columns
    student = student.reindex(
        columns=feature_columns,
        fill_value=0
    )

    # Regression prediction
    marks = reg_model.predict(student)[0]

    # Classification prediction
    result = class_model.predict(student)[0]

    status = "PASS" if result == 1 else "FAIL"

    return float(marks), status


# --------------------------------
# 5. Field Sections & Labels
# --------------------------------

FIELD_SECTIONS = [
    (
        "Student and Family Information",
        "Demographic profile and family educational background.",
        [
            ("school", "School"),
            ("sex", "Sex"),
            ("age", "Age"),
            ("address", "Address"),
            ("famsize", "Family Size"),
            ("Pstatus", "Parents' Living Status"),
            ("Medu", "Mother's Education"),
            ("Fedu", "Father's Education"),
            ("Mjob", "Mother's Occupation"),
            ("Fjob", "Father's Occupation"),
            ("guardian", "Guardian"),
        ],
    ),
    (
        "Academic Information",
        "School preferences, study habits, support resources, and prior grades.",
        [
            ("reason", "Reason for Choosing School"),
            ("traveltime", "Travel Time to School"),
            ("studytime", "Weekly Study Time"),
            ("failures", "Previous Class Failures"),
            ("schoolsup", "School Educational Support"),
            ("famsup", "Family Educational Support"),
            ("paid", "Extra Paid Classes"),
            ("G1", "First Period Grade"),
            ("G2", "Second Period Grade"),
        ],
    ),
    (
        "Lifestyle and Personal Information",
        "Extracurricular engagement, daily habits, health, and attendance.",
        [
            ("activities", "Extracurricular Activities"),
            ("nursery", "Nursery School Attendance"),
            ("higher", "Higher Education Interest"),
            ("internet", "Internet Access"),
            ("romantic", "Romantic Relationship"),
            ("famrel", "Family Relationship Quality"),
            ("freetime", "Free Time"),
            ("goout", "Going Out with Friends"),
            ("Dalc", "Workday Alcohol Consumption"),
            ("Walc", "Weekend Alcohol Consumption"),
            ("health", "Current Health Status"),
            ("absences", "School Absences"),
        ],
    ),
]

input_columns = [col for col in data.columns if col != "G3"]

# --------------------------------
# 6. Sidebar Navigation (EduMetric)
# --------------------------------

if "active_page" not in st.session_state:
    st.session_state.active_page = "Prediction Dashboard"

with st.sidebar:
    st.markdown(
        """
        <div class="sidebar-brand">
            <div class="sidebar-logo">
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor"
                     stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                    <path d="M22 10v6M2 10l10-5 10 5-10 5z"></path>
                    <path d="M6 12v5c3 3 9 3 12 0v-5"></path>
                </svg>
            </div>
            <div class="sidebar-brand-text">
                <span class="sidebar-brand-name">EduMetric</span>
                <span class="sidebar-brand-sub">Academic Analytics</span>
            </div>
        </div>
        <div class="sidebar-nav-label">Navigation</div>
        """,
        unsafe_allow_html=True
    )

    nav_items = [
        ("Prediction Dashboard", "📊  Prediction Dashboard"),
        ("Dataset Overview", "📁  Dataset Overview"),
        ("Model Overview", "⚙️  Model Overview"),
    ]

    for page_key, page_label in nav_items:
        button_type = "primary" if st.session_state.active_page == page_key else "secondary"
        if st.button(page_label, key=f"nav_{page_key}", type=button_type, use_container_width=True):
            st.session_state.active_page = page_key
            st.rerun()

    st.markdown(
        """
        <div class="sidebar-footer-card">
            <div class="sidebar-footer-title">Dual-Model Inference</div>
            <p class="sidebar-footer-text">
                Combines regression scoring (0–20 scale) with binary PASS/FAIL classification.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

# --------------------------------
# 7. Helper to Render Input Field
# --------------------------------

def render_input_widget(column, label):
    if data[column].dtype == "object":
        options = sorted(data[column].dropna().unique().tolist())
        return st.selectbox(
            label=label,
            options=options,
            key=f"input_{column}"
        )

    minimum = int(data[column].min())
    maximum = int(data[column].max())
    default = int(data[column].median())

    if minimum < maximum:
        return st.number_input(
            label=label,
            min_value=minimum,
            max_value=maximum,
            value=default,
            step=1,
            key=f"input_{column}"
        )

    return st.number_input(
        label=label,
        value=default,
        step=1,
        key=f"input_{column}"
    )

# --------------------------------
# 8. Page Views
# --------------------------------

if st.session_state.active_page == "Prediction Dashboard":

    st.markdown(
        """
        <div class="page-header">
            <span class="page-badge">EduMetric Analytics</span>
            <h1 class="page-title">Student Performance Prediction System</h1>
            <p class="page-subtitle">
                Forecast final examination scores and pass likelihood from student background, academic history, and behavioral indicators.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Top Information Cards
    kpi1, kpi2, kpi3 = st.columns(3)

    with kpi1:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">Training Records</div>
                <div class="kpi-value">{len(data):,}</div>
                <div class="kpi-meta">Historical student profiles in dataset</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with kpi2:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">Input Attributes</div>
                <div class="kpi-value">{len(input_columns)}</div>
                <div class="kpi-meta">Mapped to {len(feature_columns)} encoded model features</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with kpi3:
        st.markdown(
            """
            <div class="kpi-card">
                <div class="kpi-label">Prediction Targets</div>
                <div class="kpi-value">Marks &amp; Status</div>
                <div class="kpi-meta">Final score out of 20 and PASS / FAIL outcome</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    # Student Input Form
    with st.form("student_form"):
        user_inputs = {}
        mapped_columns = set()

        for section_idx, (section_title, section_desc, fields) in enumerate(FIELD_SECTIONS):
            available_fields = [(col, lbl) for col, lbl in fields if col in input_columns]
            if not available_fields:
                continue

            header_cls = "form-section-header" if section_idx == 0 else "form-section-header spaced"
            st.markdown(
                f"""
                <div class="{header_cls}">
                    <h2 class="form-section-title">{section_title}</h2>
                    <p class="form-section-desc">{section_desc}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

            cols = st.columns(3)
            for idx, (column, label) in enumerate(available_fields):
                mapped_columns.add(column)
                with cols[idx % 3]:
                    user_inputs[column] = render_input_widget(column, label)

        # Render any unexpected extra columns in the dataset if present
        unmapped = [col for col in input_columns if col not in mapped_columns]
        if unmapped:
            st.markdown(
                """
                <div class="form-section-header spaced">
                    <h2 class="form-section-title">Additional Information</h2>
                    <p class="form-section-desc">Supplementary attributes from the dataset.</p>
                </div>
                """,
                unsafe_allow_html=True
            )
            extra_cols = st.columns(3)
            for idx, column in enumerate(unmapped):
                with extra_cols[idx % 3]:
                    user_inputs[column] = render_input_widget(column, column)

        submit = st.form_submit_button(
            "Predict Performance",
            use_container_width=True
        )

    # Prediction Results Section
    if submit:
        try:
            ordered_inputs = [user_inputs[col] for col in input_columns]
            marks, result = predict_student(ordered_inputs)

            st.markdown(
                '<div class="results-section"><div class="results-header">Prediction Results</div></div>',
                unsafe_allow_html=True
            )

            res_col1, res_col2 = st.columns(2)

            with res_col1:
                st.markdown(
                    f"""
                    <div class="result-card result-card-marks">
                        <div class="result-card-label">Predicted Final Marks</div>
                        <div class="result-marks-value">{marks:.2f} <span style="font-size: 1.1rem; font-weight: 500; color: #475569;">/ 20</span></div>
                        <div class="result-marks-sub">Estimated final period score generated by the regression model.</div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            with res_col2:
                is_pass = result == "PASS"
                card_cls = "result-card-pass" if is_pass else "result-card-fail"
                pill_cls = "status-pill-pass" if is_pass else "status-pill-fail"
                icon_svg = (
                    '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"></polyline></svg>'
                    if is_pass
                    else '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"></line><line x1="6" y1="6" x2="18" y2="18"></line></svg>'
                )
                status_desc = (
                    "The classification model predicts the student is on track to pass."
                    if is_pass
                    else "The classification model indicates academic risk and a likely failing outcome."
                )

                st.markdown(
                    f"""
                    <div class="result-card {card_cls}">
                        <div class="result-card-label">Student Result</div>
                        <div style="margin-top: 0.25rem;">
                            <span class="{pill_cls}">{icon_svg} {result}</span>
                        </div>
                        <div class="result-marks-sub">{status_desc}</div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            st.markdown(
                """
                <div class="result-note">
                    <strong>Note:</strong> Predictions are statistical estimates generated by the trained regression and classification models based on historical student performance data.
                </div>
                """,
                unsafe_allow_html=True
            )

        except Exception as e:
            st.error(f"Prediction Error: {e}")

elif st.session_state.active_page == "Dataset Overview":

    st.markdown(
        """
        <div class="page-header">
            <span class="page-badge">Reference Data</span>
            <h1 class="page-title">Dataset Overview</h1>
            <p class="page-subtitle">
                Summary statistics and structure of the underlying <code>student-mat.csv</code> dataset used for prediction.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    avg_g3 = data["G3"].mean()
    pass_rate = (data["G3"] >= 10).mean() * 100

    d_col1, d_col2, d_col3 = st.columns(3)
    with d_col1:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">Total Student Records</div>
                <div class="kpi-value">{len(data):,}</div>
                <div class="kpi-meta">{len(data.columns)} total columns including G3 target</div>
            </div>
            """,
            unsafe_allow_html=True
        )
    with d_col2:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">Average Final Grade (G3)</div>
                <div class="kpi-value">{avg_g3:.2f} / 20</div>
                <div class="kpi-meta">Range: {int(data["G3"].min())} to {int(data["G3"].max())}</div>
            </div>
            """,
            unsafe_allow_html=True
        )
    with d_col3:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">Benchmark Pass Rate (&ge; 10)</div>
                <div class="kpi-value">{pass_rate:.1f}%</div>
                <div class="kpi-meta">Historical share meeting passing score</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("<div style='height: 1.25rem;'></div>", unsafe_allow_html=True)

    st.markdown(
        """
        <div class="info-panel">
            <h3>Sample Dataset Preview</h3>
            <p>First 10 rows loaded from <code>student-mat.csv</code>.</p>
        </div>
        """,
        unsafe_allow_html=True
    )
    st.dataframe(data.head(10), use_container_width=True)

elif st.session_state.active_page == "Model Overview":

    st.markdown(
        """
        <div class="page-header">
            <span class="page-badge">Inference Pipeline</span>
            <h1 class="page-title">Model Overview</h1>
            <p class="page-subtitle">
                Architecture and preprocessing workflow powering EduMetric predictions.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    m_col1, m_col2 = st.columns(2)
    with m_col1:
        st.markdown(
            f"""
            <div class="info-panel">
                <h3>Regression Model</h3>
                <p><strong>Artifact:</strong> <code>regression_model.pkl</code></p>
                <p><strong>Estimator:</strong> <code>{type(reg_model).__name__}</code></p>
                <p>Predicts continuous final period marks (<code>G3</code>) on a 0–20 scale.</p>
            </div>
            """,
            unsafe_allow_html=True
        )
    with m_col2:
        st.markdown(
            f"""
            <div class="info-panel">
                <h3>Classification Model</h3>
                <p><strong>Artifact:</strong> <code>classification_model.pkl</code></p>
                <p><strong>Estimator:</strong> <code>{type(class_model).__name__}</code></p>
                <p>Predicts binary academic outcome: <strong>PASS</strong> (class <code>1</code>) or <strong>FAIL</strong> (class <code>0</code>).</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown(
        f"""
        <div class="info-panel">
            <h3>Preprocessing &amp; Feature Alignment</h3>
            <ul>
                <li>Collects all <strong>{len(input_columns)}</strong> input attributes matching <code>student-mat.csv</code> (excluding <code>G3</code>).</li>
                <li>Converts categorical features into numerical indicators via one-hot encoding (<code>pd.get_dummies(..., drop_first=True, dtype=int)</code>).</li>
                <li>Aligns the encoded DataFrame against the <strong>{len(feature_columns)}</strong> saved columns in <code>feature_columns.pkl</code> with <code>fill_value=0</code>.</li>
                <li>Executes synchronized inference across both models to output Predicted Final Marks and Student Result.</li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True
    )
