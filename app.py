import os
import joblib
import pandas as pd
import streamlit as st

# --------------------------------
# 1. Page Configuration
# --------------------------------

st.set_page_config(
    page_title="EduMetric | Student Performance Prediction System",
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

    @keyframes fadeSlideIn {
        from {
            opacity: 0;
            transform: translateY(6px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    /* Subtle White & Blue Gradient Page Background */
    .stApp {
        background: linear-gradient(180deg, #EFF6FF 0%, #F8FAFC 38%, #FFFFFF 100%);
        color: #0F172A;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
    }

    .stApp p, .stApp li, .stApp label, .stApp input, .stApp button {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
    }

    /* Hide Default Streamlit Branding */
    #MainMenu { visibility: hidden; }
    footer { visibility: hidden; }
    header[data-testid="stHeader"] {
        background-color: transparent;
    }

    .block-container {
        max-width: 1120px;
        padding-top: 1.75rem;
        padding-bottom: 3rem;
    }

    /* Sidebar Design */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #FFFFFF 0%, #F8FAFF 100%) !important;
        border-right: 1px solid #CBD5E1 !important;
    }

    section[data-testid="stSidebar"] > div {
        padding-top: 1.5rem;
    }

    .sidebar-brand {
        display: flex;
        align-items: center;
        gap: 0.75rem;
        padding: 0 0.25rem 1.2rem 0.25rem;
        margin-bottom: 1.15rem;
        border-bottom: 1px solid #E2E8F0;
    }

    .sidebar-logo {
        width: 40px;
        height: 40px;
        border-radius: 10px;
        background: linear-gradient(135deg, #2563EB 0%, #1D4ED8 100%);
        display: flex;
        align-items: center;
        justify-content: center;
        color: #FFFFFF;
        box-shadow: 0 4px 10px rgba(37, 99, 235, 0.22);
        flex-shrink: 0;
    }

    .sidebar-brand-text {
        display: flex;
        flex-direction: column;
        line-height: 1.25;
    }

    .sidebar-brand-name {
        font-size: 1.1rem;
        font-weight: 700;
        color: #0F172A;
        letter-spacing: -0.01em;
    }

    .sidebar-brand-sub {
        font-size: 0.76rem;
        font-weight: 500;
        color: #334155;
    }

    .sidebar-section-label {
        font-size: 0.72rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        color: #334155;
        margin: 0.25rem 0 0.65rem 0.25rem;
    }

    /* Sidebar Navigation Buttons */
    section[data-testid="stSidebar"] .stButton {
        margin-bottom: 0.4rem;
    }

    section[data-testid="stSidebar"] .stButton > button[kind="primary"],
    section[data-testid="stSidebar"] .stButton > button[data-testid="baseButton-primary"],
    section[data-testid="stSidebar"] .stButton > button[data-testid="stBaseButton-primary"] {
        background: linear-gradient(135deg, #EFF6FF 0%, #DBEAFE 100%) !important;
        color: #1D4ED8 !important;
        border: 1px solid #93C5FD !important;
        border-left: 4px solid #2563EB !important;
        border-radius: 10px !important;
        font-weight: 600 !important;
        justify-content: flex-start !important;
        padding: 0.65rem 0.9rem !important;
        box-shadow: 0 2px 6px rgba(37, 99, 235, 0.08) !important;
    }

    section[data-testid="stSidebar"] .stButton > button[kind="secondary"],
    section[data-testid="stSidebar"] .stButton > button[data-testid="baseButton-secondary"],
    section[data-testid="stSidebar"] .stButton > button[data-testid="stBaseButton-secondary"] {
        background-color: transparent !important;
        color: #0F172A !important;
        border: 1px solid transparent !important;
        border-radius: 10px !important;
        font-weight: 500 !important;
        justify-content: flex-start !important;
        padding: 0.65rem 0.9rem !important;
        box-shadow: none !important;
    }

    section[data-testid="stSidebar"] .stButton > button[kind="secondary"]:hover,
    section[data-testid="stSidebar"] .stButton > button[data-testid="baseButton-secondary"]:hover,
    section[data-testid="stSidebar"] .stButton > button[data-testid="stBaseButton-secondary"]:hover {
        background-color: #F1F5F9 !important;
        border-color: #CBD5E1 !important;
        color: #0F172A !important;
    }

    .sidebar-step-tracker {
        margin-top: 1.5rem;
        padding: 1rem;
        background-color: #FFFFFF;
        border: 1px solid #CBD5E1;
        border-radius: 12px;
        box-shadow: 0 2px 6px rgba(15, 23, 42, 0.04);
    }

    .sidebar-tracker-title {
        font-size: 0.8rem;
        font-weight: 700;
        color: #0F172A;
        margin-bottom: 0.7rem;
    }

    .tracker-item {
        display: flex;
        align-items: center;
        gap: 0.6rem;
        padding: 0.35rem 0;
        font-size: 0.82rem;
        color: #334155;
    }

    .tracker-item.active {
        color: #1D4ED8;
        font-weight: 600;
    }

    .tracker-item.done {
        color: #0F172A;
        font-weight: 500;
    }

    .tracker-dot {
        width: 22px;
        height: 22px;
        border-radius: 999px;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-size: 0.75rem;
        font-weight: 700;
        flex-shrink: 0;
        border: 1px solid #94A3B8;
        color: #0F172A;
        background-color: #FFFFFF;
    }

    .tracker-item.active .tracker-dot {
        background-color: #2563EB;
        border-color: #2563EB;
        color: #FFFFFF;
    }

    .tracker-item.done .tracker-dot {
        background-color: #DBEAFE;
        border-color: #2563EB;
        color: #1D4ED8;
    }

    /* Main Header Card */
    .hero-header {
        background: linear-gradient(135deg, #FFFFFF 0%, #EFF6FF 100%);
        border: 1px solid #BFDBFE;
        border-radius: 14px;
        padding: 1.5rem 1.75rem;
        box-shadow: 0 4px 16px rgba(37, 99, 235, 0.07);
        margin-bottom: 1.25rem;
    }

    .hero-badge {
        display: inline-block;
        font-size: 0.75rem;
        font-weight: 600;
        color: #1D4ED8;
        background-color: #DBEAFE;
        border: 1px solid #93C5FD;
        border-radius: 999px;
        padding: 0.22rem 0.75rem;
        margin-bottom: 0.55rem;
    }

    .hero-title {
        font-size: 1.7rem;
        font-weight: 700;
        color: #0F172A;
        margin: 0 0 0.35rem 0;
        letter-spacing: -0.02em;
    }

    .hero-subtitle {
        font-size: 0.95rem;
        color: #1E293B;
        margin: 0;
        line-height: 1.5;
    }

    /* Step Progress Indicator */
    .progress-card {
        background-color: #FFFFFF;
        border: 1px solid #CBD5E1;
        border-radius: 12px;
        padding: 1.1rem 1.4rem;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
        margin-bottom: 1.25rem;
    }

    .progress-top {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 0.65rem;
        flex-wrap: wrap;
        gap: 0.5rem;
    }

    .progress-step-label {
        font-size: 0.9rem;
        font-weight: 700;
        color: #1D4ED8;
    }

    .progress-step-name {
        font-size: 0.9rem;
        font-weight: 600;
        color: #0F172A;
    }

    .progress-track {
        width: 100%;
        height: 8px;
        background-color: #E2E8F0;
        border-radius: 999px;
        overflow: hidden;
        margin-bottom: 0.85rem;
    }

    .progress-fill {
        height: 100%;
        background: linear-gradient(90deg, #2563EB 0%, #3B82F6 100%);
        border-radius: 999px;
        transition: width 0.3s ease;
    }

    .step-pills {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 0.6rem;
    }

    .step-pill {
        display: flex;
        align-items: center;
        gap: 0.5rem;
        padding: 0.5rem 0.75rem;
        border-radius: 8px;
        border: 1px solid #E2E8F0;
        background-color: #F8FAFC;
        font-size: 0.82rem;
        color: #334155;
        font-weight: 500;
    }

    .step-pill.active {
        background-color: #EFF6FF;
        border-color: #93C5FD;
        color: #1D4ED8;
        font-weight: 600;
    }

    .step-pill.completed {
        background-color: #FFFFFF;
        border-color: #BFDBFE;
        color: #0F172A;
        font-weight: 600;
    }

    .step-pill-num {
        width: 22px;
        height: 22px;
        border-radius: 999px;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-size: 0.74rem;
        font-weight: 700;
        background-color: #E2E8F0;
        color: #0F172A;
        flex-shrink: 0;
    }

    .step-pill.active .step-pill-num {
        background-color: #2563EB;
        color: #FFFFFF;
    }

    .step-pill.completed .step-pill-num {
        background-color: #DBEAFE;
        color: #1D4ED8;
    }

    /* Main Step Form Container */
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #FFFFFF !important;
        border: 1px solid #CBD5E1 !important;
        border-radius: 14px !important;
        padding: 1.5rem 1.75rem 1.75rem 1.75rem !important;
        box-shadow: 0 4px 16px rgba(15, 23, 42, 0.05) !important;
        animation: fadeSlideIn 0.25s ease-out;
    }

    .step-heading-block {
        padding-bottom: 0.85rem;
        margin-bottom: 1.15rem;
        border-bottom: 1px solid #E2E8F0;
    }

    .step-heading-title {
        font-size: 1.2rem;
        font-weight: 700;
        color: #0F172A;
        margin: 0 0 0.25rem 0;
    }

    .step-heading-desc {
        font-size: 0.88rem;
        color: #334155;
        margin: 0;
    }

    /* Field Labels */
    div[data-testid="stWidgetLabel"] label,
    div[data-testid="stWidgetLabel"] p {
        color: #0F172A !important;
        font-weight: 600 !important;
        font-size: 0.88rem !important;
        margin-bottom: 0.3rem !important;
    }

    /* Transparent Select Boxes with Thin Black Border & Black Text/Arrow */
    div[data-baseweb="select"] > div {
        background-color: transparent !important;
        background: transparent !important;
        border: 1px solid #000000 !important;
        border-radius: 8px !important;
        min-height: 44px !important;
        color: #000000 !important;
        box-shadow: none !important;
        transition: border-color 0.15s ease, box-shadow 0.15s ease;
    }

    div[data-baseweb="select"] > div:hover {
        border-color: #1D4ED8 !important;
        background-color: rgba(239, 246, 255, 0.35) !important;
    }

    div[data-baseweb="select"] > div:focus-within {
        background-color: transparent !important;
        border-color: #2563EB !important;
        box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.18) !important;
    }

    div[data-baseweb="select"] span,
    div[data-baseweb="select"] input,
    div[data-baseweb="select"] div {
        color: #000000 !important;
        background-color: transparent !important;
        font-size: 0.92rem !important;
    }

    div[data-baseweb="select"] svg {
        fill: #000000 !important;
        color: #000000 !important;
    }

    /* Selectbox Dropdown Menu */
    div[data-baseweb="popover"],
    ul[data-baseweb="menu"],
    div[role="listbox"] {
        background-color: #FFFFFF !important;
        border: 1px solid #000000 !important;
        border-radius: 8px !important;
        box-shadow: 0 10px 24px rgba(15, 23, 42, 0.12) !important;
    }

    ul[data-baseweb="menu"] li,
    div[role="option"] {
        background-color: #FFFFFF !important;
        color: #000000 !important;
        font-size: 0.9rem !important;
    }

    ul[data-baseweb="menu"] li:hover,
    div[role="option"]:hover {
        background-color: #EFF6FF !important;
        color: #1D4ED8 !important;
    }

    /* Numerical Input Controls with Visible + and - Buttons */
    div[data-testid="stNumberInput"] > div {
        background-color: #FFFFFF !important;
        border: 1px solid #0F172A !important;
        border-radius: 8px !important;
        min-height: 44px !important;
        overflow: hidden;
        transition: border-color 0.15s ease, box-shadow 0.15s ease;
    }

    div[data-testid="stNumberInput"] > div:hover {
        border-color: #1D4ED8 !important;
    }

    div[data-testid="stNumberInput"] > div:focus-within {
        border-color: #2563EB !important;
        box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.18) !important;
    }

    div[data-testid="stNumberInput"] input {
        background-color: #FFFFFF !important;
        color: #000000 !important;
        font-weight: 600 !important;
        font-size: 0.94rem !important;
        height: 42px !important;
    }

    div[data-testid="stNumberInput"] button {
        background-color: #F8FAFC !important;
        color: #000000 !important;
        border-left: 1px solid #0F172A !important;
        width: 38px !important;
        height: 42px !important;
        transition: background-color 0.15s ease, color 0.15s ease;
    }

    div[data-testid="stNumberInput"] button:hover:not(:disabled) {
        background-color: #DBEAFE !important;
        color: #1D4ED8 !important;
    }

    div[data-testid="stNumberInput"] button:disabled {
        opacity: 0.45 !important;
    }

    div[data-testid="stNumberInput"] button svg {
        fill: #000000 !important;
        color: #000000 !important;
    }

    /* Action Buttons inside Main Area */
    .main-area-divider {
        margin-top: 1.35rem;
        margin-bottom: 1rem;
        border-top: 1px solid #E2E8F0;
    }

    div[data-testid="stMain"] .stButton > button[kind="primary"],
    div[data-testid="stMain"] .stButton > button[data-testid="baseButton-primary"],
    div[data-testid="stMain"] .stButton > button[data-testid="stBaseButton-primary"] {
        background: linear-gradient(135deg, #2563EB 0%, #1D4ED8 100%) !important;
        color: #FFFFFF !important;
        border: 1px solid #1D4ED8 !important;
        border-radius: 8px !important;
        padding: 0.65rem 1.35rem !important;
        font-weight: 600 !important;
        font-size: 0.95rem !important;
        min-height: 44px !important;
        box-shadow: 0 3px 10px rgba(37, 99, 235, 0.24) !important;
        transition: transform 0.12s ease, box-shadow 0.15s ease !important;
    }

    div[data-testid="stMain"] .stButton > button[kind="primary"]:hover,
    div[data-testid="stMain"] .stButton > button[data-testid="baseButton-primary"]:hover,
    div[data-testid="stMain"] .stButton > button[data-testid="stBaseButton-primary"]:hover {
        background: linear-gradient(135deg, #1D4ED8 0%, #1E40AF 100%) !important;
        box-shadow: 0 5px 14px rgba(29, 78, 216, 0.32) !important;
        transform: translateY(-1px);
    }

    div[data-testid="stMain"] .stButton > button[kind="secondary"],
    div[data-testid="stMain"] .stButton > button[data-testid="baseButton-secondary"],
    div[data-testid="stMain"] .stButton > button[data-testid="stBaseButton-secondary"] {
        background-color: #FFFFFF !important;
        color: #0F172A !important;
        border: 1px solid #0F172A !important;
        border-radius: 8px !important;
        padding: 0.65rem 1.35rem !important;
        font-weight: 600 !important;
        font-size: 0.95rem !important;
        min-height: 44px !important;
        transition: background-color 0.15s ease, border-color 0.15s ease !important;
    }

    div[data-testid="stMain"] .stButton > button[kind="secondary"]:hover,
    div[data-testid="stMain"] .stButton > button[data-testid="baseButton-secondary"]:hover,
    div[data-testid="stMain"] .stButton > button[data-testid="stBaseButton-secondary"]:hover {
        background-color: #F1F5F9 !important;
        border-color: #1D4ED8 !important;
        color: #1D4ED8 !important;
    }

    /* Prediction Results Cards */
    .results-wrapper {
        margin-top: 1.5rem;
        animation: fadeSlideIn 0.25s ease-out;
    }

    .results-title {
        font-size: 1.2rem;
        font-weight: 700;
        color: #0F172A;
        margin: 0 0 0.85rem 0;
    }

    .result-card {
        background: linear-gradient(180deg, #FFFFFF 0%, #F8FAFC 100%);
        border: 1px solid #CBD5E1;
        border-radius: 12px;
        padding: 1.5rem;
        box-shadow: 0 4px 14px rgba(15, 23, 42, 0.05);
        height: 100%;
    }

    .result-card-marks {
        border-top: 4px solid #2563EB;
    }

    .result-card-pass {
        border-top: 4px solid #16A34A;
    }

    .result-card-fail {
        border-top: 4px solid #DC2626;
    }

    .result-label {
        font-size: 0.8rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        color: #334155;
        margin-bottom: 0.6rem;
    }

    .result-score {
        font-size: 2.15rem;
        font-weight: 700;
        color: #0F172A;
        line-height: 1.15;
    }

    .result-score span {
        font-size: 1.1rem;
        font-weight: 600;
        color: #334155;
    }

    .result-subtext {
        font-size: 0.88rem;
        color: #334155;
        margin-top: 0.55rem;
        line-height: 1.45;
    }

    .status-badge-pass {
        display: inline-flex;
        align-items: center;
        gap: 0.45rem;
        padding: 0.45rem 1rem;
        border-radius: 999px;
        background-color: #DCFCE7;
        border: 1px solid #86EFAC;
        color: #166534;
        font-size: 1.1rem;
        font-weight: 700;
    }

    .status-badge-fail {
        display: inline-flex;
        align-items: center;
        gap: 0.45rem;
        padding: 0.45rem 1rem;
        border-radius: 999px;
        background-color: #FEE2E2;
        border: 1px solid #FCA5A5;
        color: #991B1B;
        font-size: 1.1rem;
        font-weight: 700;
    }

    .result-note {
        margin-top: 1rem;
        padding: 0.9rem 1.15rem;
        background-color: #EFF6FF;
        border: 1px solid #BFDBFE;
        border-radius: 10px;
        font-size: 0.87rem;
        color: #0F172A;
    }

    /* Guide Cards */
    .guide-card {
        background-color: #FFFFFF;
        border: 1px solid #CBD5E1;
        border-radius: 12px;
        padding: 1.35rem 1.5rem;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
        margin-bottom: 1rem;
    }

    .guide-card h3 {
        font-size: 1.05rem;
        font-weight: 700;
        color: #0F172A;
        margin: 0 0 0.45rem 0;
    }

    .guide-card p, .guide-card li {
        font-size: 0.92rem;
        color: #1E293B;
        line-height: 1.6;
    }

    /* Footer */
    .app-footer {
        margin-top: 2.5rem;
        padding-top: 1.1rem;
        border-top: 1px solid #CBD5E1;
        display: flex;
        justify-content: space-between;
        align-items: center;
        flex-wrap: wrap;
        gap: 0.5rem;
        font-size: 0.84rem;
        color: #334155;
    }

    @media (max-width: 768px) {
        .step-pills {
            grid-template-columns: 1fr;
        }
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
# 5. Full Field Names, Placeholders, & Option Labels
# --------------------------------

FIELD_LABELS = {
    "school": "School Name",
    "sex": "Gender",
    "age": "Age",
    "address": "Home Address Type",
    "famsize": "Family Size",
    "Pstatus": "Parents' Living Status",
    "Medu": "Mother's Education Level",
    "Fedu": "Father's Education Level",
    "Mjob": "Mother's Occupation",
    "Fjob": "Father's Occupation",
    "reason": "Reason for Choosing School",
    "guardian": "Guardian",
    "traveltime": "Travel Time to School",
    "studytime": "Weekly Study Time",
    "failures": "Previous Class Failures",
    "schoolsup": "School Educational Support",
    "famsup": "Family Educational Support",
    "paid": "Extra Paid Classes",
    "activities": "Extracurricular Activities",
    "nursery": "Nursery School Attendance",
    "higher": "Interest in Higher Education",
    "internet": "Internet Access at Home",
    "romantic": "Romantic Relationship",
    "famrel": "Family Relationship Quality",
    "freetime": "Free Time After School",
    "goout": "Going Out with Friends",
    "Dalc": "Workday Alcohol Consumption",
    "Walc": "Weekend Alcohol Consumption",
    "health": "Current Health Status",
    "absences": "School Absences",
    "G1": "First Period Examination Marks",
    "G2": "Second Period Examination Marks",
}

FIELD_PLACEHOLDERS = {
    "school": "Select School",
    "sex": "Select Gender",
    "address": "Select Address Type",
    "famsize": "Select Family Size",
    "Pstatus": "Select Living Status",
    "Mjob": "Select Mother's Occupation",
    "Fjob": "Select Father's Occupation",
    "reason": "Select Reason for Choosing School",
    "guardian": "Select Guardian",
    "schoolsup": "Select School Educational Support",
    "famsup": "Select Family Educational Support",
    "paid": "Select Extra Paid Classes Option",
    "activities": "Select Extracurricular Activities Option",
    "nursery": "Select Nursery Attendance Option",
    "higher": "Select Higher Education Interest",
    "internet": "Select Home Internet Access",
    "romantic": "Select Romantic Relationship Status",
}

OPTION_LABELS = {
    "school": {
        "GP": "Gabriel Pereira School",
        "MS": "Mousinho da Silveira School",
    },
    "sex": {
        "F": "Female",
        "M": "Male",
    },
    "address": {
        "U": "Urban Area",
        "R": "Rural Area",
    },
    "famsize": {
        "LE3": "3 or Fewer Members",
        "GT3": "More than 3 Members",
    },
    "Pstatus": {
        "T": "Living Together",
        "A": "Living Apart",
    },
    "Mjob": {
        "teacher": "Teacher",
        "health": "Healthcare",
        "services": "Civil Services",
        "at_home": "At Home",
        "other": "Other",
    },
    "Fjob": {
        "teacher": "Teacher",
        "health": "Healthcare",
        "services": "Civil Services",
        "at_home": "At Home",
        "other": "Other",
    },
    "reason": {
        "home": "Close to Home",
        "reputation": "School Reputation",
        "course": "Course Preference",
        "other": "Other",
    },
    "guardian": {
        "mother": "Mother",
        "father": "Father",
        "other": "Other",
    },
    "schoolsup": {"yes": "Yes", "no": "No"},
    "famsup": {"yes": "Yes", "no": "No"},
    "paid": {"yes": "Yes", "no": "No"},
    "activities": {"yes": "Yes", "no": "No"},
    "nursery": {"yes": "Yes", "no": "No"},
    "higher": {"yes": "Yes", "no": "No"},
    "internet": {"yes": "Yes", "no": "No"},
    "romantic": {"yes": "Yes", "no": "No"},
}

STEPS = [
    {
        "number": 1,
        "short_title": "Student & Family",
        "title": "Step 1: Student and Family Information",
        "description": "Enter the student's personal profile, household details, and family background.",
        "fields": [
            "school",
            "sex",
            "age",
            "address",
            "famsize",
            "Pstatus",
            "Medu",
            "Fedu",
            "Mjob",
            "Fjob",
            "reason",
            "guardian",
        ],
    },
    {
        "number": 2,
        "short_title": "Academic",
        "title": "Step 2: Academic Information",
        "description": "Provide study habits, educational support details, and prior period examination marks.",
        "fields": [
            "traveltime",
            "studytime",
            "failures",
            "schoolsup",
            "famsup",
            "paid",
            "G1",
            "G2",
        ],
    },
    {
        "number": 3,
        "short_title": "Lifestyle & Personal",
        "title": "Step 3: Lifestyle and Personal Information",
        "description": "Complete extracurricular participation, daily routine, health, and attendance details.",
        "fields": [
            "activities",
            "nursery",
            "higher",
            "internet",
            "romantic",
            "famrel",
            "freetime",
            "goout",
            "Dalc",
            "Walc",
            "health",
            "absences",
        ],
    },
]

input_columns = [col for col in data.columns if col != "G3"]

# Ensure any extra columns present in the dataset are included in Step 3
mapped_fields = {col for step in STEPS for col in step["fields"]}
for col in input_columns:
    if col not in mapped_fields:
        STEPS[2]["fields"].append(col)

# --------------------------------
# 6. Session State Initialization
# --------------------------------

if "active_page" not in st.session_state:
    st.session_state.active_page = "Performance Prediction"

if "current_step" not in st.session_state:
    st.session_state.current_step = 1

if "form_values" not in st.session_state:
    initial_values = {}
    for col in input_columns:
        if data[col].dtype == "object":
            initial_values[col] = None
        else:
            initial_values[col] = int(data[col].median())
    st.session_state.form_values = initial_values

if "validation_error" not in st.session_state:
    st.session_state.validation_error = None

if "prediction_result" not in st.session_state:
    st.session_state.prediction_result = None

# --------------------------------
# 7. Helper Functions
# --------------------------------

def get_field_label(column):
    return FIELD_LABELS.get(column, column.replace("_", " ").title())


def get_step_fields(step_number):
    step_def = STEPS[step_number - 1]
    return [col for col in step_def["fields"] if col in input_columns]


def validate_fields(columns_to_check):
    missing = []
    for col in columns_to_check:
        val = st.session_state.form_values.get(col)
        if val is None or (isinstance(val, str) and val.strip() == ""):
            missing.append(get_field_label(col))
    return missing


def render_field(column):
    label = get_field_label(column)

    if data[column].dtype == "object":
        options = sorted(data[column].dropna().unique().tolist())
        saved_val = st.session_state.form_values.get(column)
        default_index = options.index(saved_val) if saved_val in options else None
        placeholder = FIELD_PLACEHOLDERS.get(column, f"Select {label}")
        label_map = OPTION_LABELS.get(column, {})

        selected = st.selectbox(
            label=label,
            options=options,
            index=default_index,
            placeholder=placeholder,
            format_func=lambda opt, m=label_map: m.get(opt, str(opt)),
            key=f"widget_{column}"
        )
        st.session_state.form_values[column] = selected
        return

    minimum = int(data[column].min())
    maximum = int(data[column].max())
    default = int(data[column].median())
    saved_val = st.session_state.form_values.get(column, default)
    if saved_val is None:
        saved_val = default
    saved_val = max(minimum, min(maximum, int(saved_val)))

    if minimum < maximum:
        entered = st.number_input(
            label=label,
            min_value=minimum,
            max_value=maximum,
            value=saved_val,
            step=1,
            key=f"widget_{column}"
        )
    else:
        entered = st.number_input(
            label=label,
            value=saved_val,
            step=1,
            key=f"widget_{column}"
        )

    st.session_state.form_values[column] = int(entered)


def reset_assessment():
    for col in input_columns:
        if data[col].dtype == "object":
            st.session_state.form_values[col] = None
        else:
            st.session_state.form_values[col] = int(data[col].median())
    st.session_state.current_step = 1
    st.session_state.validation_error = None
    st.session_state.prediction_result = None

# --------------------------------
# 8. Sidebar Navigation
# --------------------------------

with st.sidebar:
    st.markdown(
        """
        <div class="sidebar-brand">
            <div class="sidebar-logo">
                <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor"
                     stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                    <path d="M22 10v6M2 10l10-5 10 5-10 5z"></path>
                    <path d="M6 12v5c3 3 9 3 12 0v-5"></path>
                </svg>
            </div>
            <div class="sidebar-brand-text">
                <span class="sidebar-brand-name">EduMetric</span>
                <span class="sidebar-brand-sub">Performance Portal</span>
            </div>
        </div>
        <div class="sidebar-section-label">Menu</div>
        """,
        unsafe_allow_html=True
    )

    nav_options = [
        ("Performance Prediction", "📋  Performance Prediction"),
        ("Assessment Guide", "📘  Assessment Guide"),
    ]

    for nav_key, nav_label in nav_options:
        btn_type = "primary" if st.session_state.active_page == nav_key else "secondary"
        if st.button(nav_label, key=f"sidebar_nav_{nav_key}", type=btn_type, use_container_width=True):
            st.session_state.active_page = nav_key
            st.rerun()

    # Step Progress Summary in Sidebar
    tracker_rows = []
    for step_info in STEPS:
        s_num = step_info["number"]
        s_name = step_info["short_title"]
        if s_num < st.session_state.current_step:
            cls = "tracker-item done"
            symbol = "✓"
        elif s_num == st.session_state.current_step:
            cls = "tracker-item active"
            symbol = str(s_num)
        else:
            cls = "tracker-item"
            symbol = str(s_num)
        tracker_rows.append(
            f'<div class="{cls}"><span class="tracker-dot">{symbol}</span><span>{s_name}</span></div>'
        )

    st.markdown(
        f"""
        <div class="sidebar-step-tracker">
            <div class="sidebar-tracker-title">Assessment Progress</div>
            {"".join(tracker_rows)}
        </div>
        """,
        unsafe_allow_html=True
    )

# --------------------------------
# 9. Main Content Views
# --------------------------------

if st.session_state.active_page == "Performance Prediction":

    st.markdown(
        """
        <div class="hero-header">
            <span class="hero-badge">EduMetric Platform</span>
            <h1 class="hero-title">Student Performance Prediction System</h1>
            <p class="hero-subtitle">
                Complete the three-step student assessment below to estimate final examination marks and overall pass status.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    current_step = st.session_state.current_step
    active_step_info = STEPS[current_step - 1]
    progress_percent = int((current_step / 3) * 100)

    # Progress Bar & Step Pills
    pills_html = []
    for step_info in STEPS:
        s_num = step_info["number"]
        if s_num < current_step:
            pill_cls = "step-pill completed"
            pill_num = "✓"
        elif s_num == current_step:
            pill_cls = "step-pill active"
            pill_num = str(s_num)
        else:
            pill_cls = "step-pill"
            pill_num = str(s_num)
        pills_html.append(
            f'<div class="{pill_cls}"><span class="step-pill-num">{pill_num}</span><span>{step_info["short_title"]}</span></div>'
        )

    st.markdown(
        f"""
        <div class="progress-card">
            <div class="progress-top">
                <span class="progress-step-label">Step {current_step} of 3</span>
                <span class="progress-step-name">{active_step_info["title"]}</span>
            </div>
            <div class="progress-track">
                <div class="progress-fill" style="width: {progress_percent}%;"></div>
            </div>
            <div class="step-pills">
                {"".join(pills_html)}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Current Step Form Card (Only Current Step Is Rendered)
    with st.container(border=True):
        st.markdown(
            f"""
            <div class="step-heading-block">
                <h2 class="step-heading-title">{active_step_info["title"]}</h2>
                <p class="step-heading-desc">{active_step_info["description"]}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        step_fields = get_step_fields(current_step)
        cols = st.columns(3)

        for idx, col_name in enumerate(step_fields):
            with cols[idx % 3]:
                render_field(col_name)

        if st.session_state.validation_error:
            st.error(st.session_state.validation_error)

        st.markdown('<div class="main-area-divider"></div>', unsafe_allow_html=True)

        # Navigation Buttons per Step
        if current_step == 1:
            nav_spacer, nav_next = st.columns([4, 1])
            with nav_next:
                if st.button("Next →", key="btn_next_step1", type="primary", use_container_width=True):
                    missing_fields = validate_fields(step_fields)
                    if missing_fields:
                        st.session_state.validation_error = (
                            "Please complete all required fields before proceeding: "
                            + ", ".join(missing_fields)
                            + "."
                        )
                        st.rerun()
                    else:
                        st.session_state.validation_error = None
                        st.session_state.current_step = 2
                        st.rerun()

        elif current_step == 2:
            nav_prev, nav_spacer, nav_next = st.columns([1, 3, 1])
            with nav_prev:
                if st.button("← Previous", key="btn_prev_step2", type="secondary", use_container_width=True):
                    st.session_state.validation_error = None
                    st.session_state.current_step = 1
                    st.rerun()
            with nav_next:
                if st.button("Next →", key="btn_next_step2", type="primary", use_container_width=True):
                    missing_fields = validate_fields(step_fields)
                    if missing_fields:
                        st.session_state.validation_error = (
                            "Please complete all required fields before proceeding: "
                            + ", ".join(missing_fields)
                            + "."
                        )
                        st.rerun()
                    else:
                        st.session_state.validation_error = None
                        st.session_state.current_step = 3
                        st.rerun()

        elif current_step == 3:
            nav_prev, nav_spacer, nav_predict = st.columns([1, 2.5, 1.5])
            with nav_prev:
                if st.button("← Previous", key="btn_prev_step3", type="secondary", use_container_width=True):
                    st.session_state.validation_error = None
                    st.session_state.current_step = 2
                    st.rerun()
            with nav_predict:
                if st.button("Predict Performance", key="btn_predict_final", type="primary", use_container_width=True):
                    missing_all = validate_fields(input_columns)
                    if missing_all:
                        st.session_state.validation_error = (
                            "Please complete all required fields before predicting: "
                            + ", ".join(missing_all)
                            + "."
                        )
                        st.rerun()
                    else:
                        try:
                            ordered_inputs = [st.session_state.form_values[col] for col in input_columns]
                            marks, status = predict_student(ordered_inputs)
                            st.session_state.validation_error = None
                            st.session_state.prediction_result = {
                                "marks": marks,
                                "status": status,
                            }
                        except Exception as e:
                            st.session_state.validation_error = f"Unable to generate prediction: {e}"
                        st.rerun()

    # Separate Professional Results Section
    if st.session_state.prediction_result is not None:
        marks = st.session_state.prediction_result["marks"]
        status = st.session_state.prediction_result["status"]
        is_pass = status == "PASS"

        st.markdown(
            '<div class="results-wrapper"><h2 class="results-title">Prediction Results</h2></div>',
            unsafe_allow_html=True
        )

        res_col1, res_col2 = st.columns(2)

        with res_col1:
            st.markdown(
                f"""
                <div class="result-card result-card-marks">
                    <div class="result-label">Predicted Final Marks</div>
                    <div class="result-score">{marks:.2f} <span>/ 20</span></div>
                    <div class="result-subtext">
                        Estimated final examination score on the standard 0 to 20 academic scale.
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

        with res_col2:
            card_cls = "result-card-pass" if is_pass else "result-card-fail"
            badge_cls = "status-badge-pass" if is_pass else "status-badge-fail"
            badge_icon = (
                '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"></polyline></svg>'
                if is_pass
                else '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"></line><line x1="6" y1="6" x2="18" y2="18"></line></svg>'
            )
            outcome_msg = (
                "The student is projected to meet the passing standard."
                if is_pass
                else "The student may require additional academic support to reach the passing standard."
            )

            st.markdown(
                f"""
                <div class="result-card {card_cls}">
                    <div class="result-label">Student Result</div>
                    <div>
                        <span class="{badge_cls}">{badge_icon} {status}</span>
                    </div>
                    <div class="result-subtext">{outcome_msg}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

        st.markdown(
            """
            <div class="result-note">
                <strong>Advisory Note:</strong> Predicted marks and Pass or Fail outcomes are estimates intended to support academic advising and timely student guidance.
            </div>
            """,
            unsafe_allow_html=True
        )

        reset_spacer, reset_col = st.columns([4, 1.3])
        with reset_col:
            if st.button("Start New Assessment", key="btn_reset_assessment", type="secondary", use_container_width=True):
                reset_assessment()
                st.rerun()

elif st.session_state.active_page == "Assessment Guide":

    st.markdown(
        """
        <div class="hero-header">
            <span class="hero-badge">User Guide</span>
            <h1 class="hero-title">Assessment Guide</h1>
            <p class="hero-subtitle">
                Overview of the three-step student assessment process and how to interpret your results.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="guide-card">
            <h3>1. Step-by-Step Information Collection</h3>
            <ul>
                <li><strong>Step 1 – Student and Family Information:</strong> Captures school selection, gender, age, home address type, family size, parent details, and guardian information.</li>
                <li><strong>Step 2 – Academic Information:</strong> Records travel time, weekly study time, previous class failures, educational support, and first and second period examination marks.</li>
                <li><strong>Step 3 – Lifestyle and Personal Information:</strong> Collects extracurricular activities, internet access, family relationship quality, free time, health status, and school absences.</li>
            </ul>
        </div>
        <div class="guide-card">
            <h3>2. Interpreting Numerical Scales</h3>
            <p>
                Several fields—such as Parent Education Level, Travel Time to School, Family Relationship Quality, Free Time After School, Going Out with Friends, Alcohol Consumption, and Current Health Status—use structured numerical rating scales bounded automatically to valid values. Use the <strong>+</strong> and <strong>−</strong> buttons to adjust each value accurately.
            </p>
        </div>
        <div class="guide-card">
            <h3>3. Understanding Prediction Results</h3>
            <p>
                After submitting Step 3, EduMetric provides two clear indicators: <strong>Predicted Final Marks</strong> (scored out of 20) and <strong>Student Result</strong> (<strong>PASS</strong> or <strong>FAIL</strong>) to help educators and families plan timely academic support.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

# --------------------------------
# 10. Clean Footer
# --------------------------------

st.markdown(
    """
    <div class="app-footer">
        <span><strong>EduMetric</strong> &middot; Student Performance Prediction System</span>
        <span>Built for clarity, accuracy, and educational support</span>
    </div>
    """,
    unsafe_allow_html=True
)
