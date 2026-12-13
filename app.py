import streamlit as st
import pandas as pd
import joblib
import os

# --------------------------------
# 1. Page Configuration
# --------------------------------

st.set_page_config(
    page_title="EduPredict | Student Performance Analytics",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --------------------------------
# 2. Full Forms & Value Mappings
# --------------------------------

COLUMN_FULL_NAMES = {
    "school": "Student's School",
    "sex": "Student's Gender",
    "age": "Student's Age",
    "address": "Home Address Type",
    "famsize": "Family Size",
    "Pstatus": "Parents' Cohabitation Status",
    "Medu": "Mother's Education",
    "Fedu": "Father's Education",
    "Mjob": "Mother's Job",
    "Fjob": "Father's Job",
    "reason": "Reason for Choosing School",
    "guardian": "Student's Guardian",
    "traveltime": "Travel Time to School",
    "studytime": "Weekly Study Time",
    "failures": "Number of Past Class Failures",
    "schoolsup": "Extra Educational Support",
    "famsup": "Family Educational Support",
    "paid": "Extra Paid Classes",
    "activities": "Extracurricular Activities",
    "nursery": "Attended Nursery School",
    "higher": "Wants Higher Education",
    "internet": "Internet Access at Home",
    "romantic": "Romantic Relationship",
    "famrel": "Family Relationship Quality",
    "freetime": "Free Time After School",
    "goout": "Going Out with Friends",
    "Dalc": "Workday Alcohol Consumption",
    "Walc": "Weekend Alcohol Consumption",
    "health": "Current Health Status",
    "absences": "Number of School Absences",
    "G1": "First Period Grade",
    "G2": "Second Period Grade",
    "G3": "Final Grade"
}

VALUE_FULL_NAMES = {
    # School
    "GP": "Gabriel Pereira School",
    "MS": "Mousinho da Silveira School",
    # Gender
    "F": "Female",
    "M": "Male",
    # Address
    "U": "Urban",
    "R": "Rural",
    # Family Size
    "LE3": "Less than or Equal to 3 Family Members",
    "GT3": "Greater than 3 Family Members",
    # Parents' Cohabitation Status
    "T": "Parents Living Together",
    "A": "Parents Living Apart",
    # Jobs
    "teacher": "Teacher",
    "health": "Health Care Related",
    "services": "Civil Services (e.g. Administrative or Police)",
    "at_home": "At Home",
    "other": "Other",
    # Reason
    "home": "Close to Home",
    "reputation": "School Reputation",
    "course": "Course Preference",
    # Guardian
    "mother": "Mother",
    "father": "Father",
    # Yes / No
    "yes": "Yes",
    "no": "No"
}

FIELD_HELP_TEXT = {
    "Medu": "0: None, 1: Primary (4th grade), 2: 5th–9th grade, 3: Secondary, 4: Higher education",
    "Fedu": "0: None, 1: Primary (4th grade), 2: 5th–9th grade, 3: Secondary, 4: Higher education",
    "traveltime": "1: <15 min, 2: 15–30 min, 3: 30 min–1 hour, 4: >1 hour",
    "studytime": "1: <2 hours, 2: 2–5 hours, 3: 5–10 hours, 4: >10 hours",
    "failures": "Number of past class failures (0 to 3)",
    "famrel": "Quality of family relationships (1: Very bad to 5: Excellent)",
    "freetime": "Free time after school (1: Very low to 5: Very high)",
    "goout": "Going out with friends (1: Very low to 5: Very high)",
    "Dalc": "Workday alcohol consumption (1: Very low to 5: Very high)",
    "Walc": "Weekend alcohol consumption (1: Very low to 5: Very high)",
    "health": "Current health status (1: Very bad to 5: Very good)",
    "absences": "Total number of school absences (0 to 93)",
    "G1": "First period grade (0 to 20)",
    "G2": "Second period grade (0 to 20)",
    "age": "Student's age in years (15 to 22)"
}

def format_option_label(raw_val):
    val_str = str(raw_val)
    if val_str in VALUE_FULL_NAMES:
        return VALUE_FULL_NAMES[val_str]
    return val_str.replace("_", " ").capitalize()

# --------------------------------
# 3. Custom CSS (Uniform 1.5px Black Borders, Dark Metric Card)
# --------------------------------

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    :root {
        --background-color: #F4F7FB !important;
        --secondary-background-color: transparent !important;
        --text-color: #000000 !important;
        --primary-color: #1D4ED8 !important;
    }

    html, body, [class*="css"], [data-testid="stAppViewContainer"], [data-testid="stMain"] {
        font-family: 'Plus Jakarta Sans', sans-serif !important;
        background-color: #F4F7FB !important;
        color: #000000 !important;
    }

    header[data-testid="stHeader"] {
        background: transparent !important;
    }
    #MainMenu, footer {
        visibility: hidden;
    }

    .block-container {
        padding-top: 1.8rem !important;
        padding-bottom: 3rem !important;
        max-width: 1200px !important;
    }

    /* Top Brand Bar */
    .top-navbar {
        display: flex;
        justify-content: space-between;
        align-items: center;
        background: #FFFFFF;
        padding: 0.9rem 1.8rem;
        border-radius: 12px;
        border: 1px solid #DBEAFE;
        margin-bottom: 1.5rem;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.03);
    }
    .brand-logo {
        font-weight: 800;
        font-size: 1.15rem;
        color: #0D47A1;
    }
    .brand-badge {
        background: #EFF6FF;
        color: #1D4ED8;
        font-size: 0.78rem;
        font-weight: 700;
        padding: 0.3rem 0.85rem;
        border-radius: 999px;
        border: 1px solid #BFDBFE;
    }

    /* Hero Header */
    .hero-banner {
        background: linear-gradient(125deg, #0A2540 0%, #0D47A1 55%, #1E88E5 100%);
        padding: 2.3rem 2.6rem;
        border-radius: 16px;
        color: #FFFFFF;
        box-shadow: 0 12px 28px rgba(13, 71, 161, 0.16);
        margin-bottom: 2rem;
    }
    .hero-banner h1 {
        color: #FFFFFF !important;
        font-size: 2.1rem !important;
        font-weight: 800 !important;
        margin: 0 0 0.45rem 0 !important;
    }
    .hero-banner p {
        color: #DBEAFE !important;
        -webkit-text-fill-color: #DBEAFE !important;
        font-size: 1rem !important;
        margin: 0 !important;
        max-width: 750px;
    }

    /* Main Form Card */
    div[data-testid="stForm"] {
        background-color: #FFFFFF !important;
        border: 1px solid #DBEAFE !important;
        border-radius: 16px !important;
        padding: 2.2rem 2.5rem !important;
        box-shadow: 0 6px 24px rgba(15, 23, 42, 0.05) !important;
    }

    /* Section Header Styling */
    .form-section-header {
        border-left: 4px solid #1D4ED8;
        padding-left: 0.85rem;
        margin-top: 1.4rem;
        margin-bottom: 1rem;
    }
    .form-section-header:first-child {
        margin-top: 0;
    }
    .form-section-title {
        font-size: 1.12rem;
        font-weight: 700;
        color: #0D47A1;
        margin: 0;
    }
    .form-section-sub {
        font-size: 0.84rem;
        color: #475569;
        margin: 0.15rem 0 0 0;
    }

    /* All Field Labels in Pure Black */
    label[data-testid="stWidgetLabel"],
    label[data-testid="stWidgetLabel"] p,
    label[data-testid="stWidgetLabel"] span {
        color: #000000 !important;
        -webkit-text-fill-color: #000000 !important;
        font-weight: 600 !important;
        font-size: 0.88rem !important;
        opacity: 1 !important;
    }

    /* ============================================================
       UNIFORM 1.5px BLACK BORDER ON ALL SELECT BOXES & NUMBER INPUTS
       ============================================================ */

    /* Reset all inner borders/backgrounds first so no double borders occur */
    div[data-testid="stSelectbox"] *,
    div[data-testid="stNumberInput"] * {
        box-sizing: border-box !important;
    }

    div[data-testid="stSelectbox"] div,
    div[data-baseweb="select"],
    div[data-baseweb="select"] * {
        background-color: transparent !important;
        background: transparent !important;
        color: #000000 !important;
        -webkit-text-fill-color: #000000 !important;
        opacity: 1 !important;
        border: none !important;
        box-shadow: none !important;
    }

    /* Single uniform outer border for Selectbox */
    div[data-baseweb="select"] > div:first-child {
        border: 1.5px solid #000000 !important;
        border-radius: 8px !important;
        min-height: 44px !important;
        height: 44px !important;
        padding-left: 4px !important;
    }

    div[data-baseweb="select"] > div:first-child:hover,
    div[data-baseweb="select"] > div:first-child:focus-within {
        border: 1.5px solid #000000 !important;
        box-shadow: 0 0 0 2px rgba(0, 0, 0, 0.1) !important;
    }

    div[data-baseweb="select"] svg {
        fill: #000000 !important;
        color: #000000 !important;
    }

    /* Dropdown Menu Popup List */
    div[data-baseweb="popover"],
    div[data-baseweb="popover"] > div,
    ul[role="listbox"] {
        background-color: #FFFFFF !important;
        border: 1.5px solid #000000 !important;
        border-radius: 10px !important;
        box-shadow: 0 10px 25px rgba(15, 23, 42, 0.12) !important;
    }
    ul[role="listbox"] li,
    ul[role="listbox"] li * {
        background-color: #FFFFFF !important;
        color: #000000 !important;
        -webkit-text-fill-color: #000000 !important;
        font-weight: 500 !important;
    }
    ul[role="listbox"] li:hover,
    ul[role="listbox"] li[aria-selected="true"] {
        background-color: #EFF6FF !important;
        color: #000000 !important;
        font-weight: 700 !important;
    }

    /* Reset all inner borders/backgrounds on Number Input */
    div[data-testid="stNumberInput"] div,
    div[data-baseweb="base-input"],
    div[data-baseweb="input"],
    div[data-testid="stNumberInput"] input {
        background-color: transparent !important;
        background: transparent !important;
        color: #000000 !important;
        -webkit-text-fill-color: #000000 !important;
        font-weight: 600 !important;
        opacity: 1 !important;
        border: none !important;
        box-shadow: none !important;
    }

    /* Single uniform outer border for Number Input (exact match to Selectbox) */
    div[data-testid="stNumberInput"] > div {
        border: 1.5px solid #000000 !important;
        border-radius: 8px !important;
        min-height: 44px !important;
        height: 44px !important;
        background-color: transparent !important;
        overflow: hidden !important;
    }

    div[data-testid="stNumberInput"] > div:hover,
    div[data-testid="stNumberInput"] > div:focus-within {
        border: 1.5px solid #000000 !important;
        box-shadow: 0 0 0 2px rgba(0, 0, 0, 0.1) !important;
    }

    /* +/- Stepper Buttons */
    div[data-testid="stNumberInput"] button {
        background-color: transparent !important;
        color: #000000 !important;
        border: none !important;
        border-left: 1.5px solid #000000 !important;
        border-radius: 0 !important;
        height: 100% !important;
        transition: all 0.15s ease !important;
    }
    div[data-testid="stNumberInput"] button:hover {
        background-color: #000000 !important;
        color: #FFFFFF !important;
    }
    div[data-testid="stNumberInput"] button svg {
        fill: currentColor !important;
        color: currentColor !important;
    }

    /* ============================================================
       SUBMIT BUTTON
       ============================================================ */
    div[data-testid="stFormSubmitButton"] button {
        background: linear-gradient(135deg, #1D4ED8 0%, #2563EB 100%) !important;
        color: #FFFFFF !important;
        -webkit-text-fill-color: #FFFFFF !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 0.9rem 2rem !important;
        font-size: 1.05rem !important;
        font-weight: 700 !important;
        box-shadow: 0 6px 18px rgba(37, 99, 235, 0.28) !important;
        transition: all 0.2s ease !important;
        margin-top: 1.2rem;
    }
    div[data-testid="stFormSubmitButton"] button p {
        color: #FFFFFF !important;
        -webkit-text-fill-color: #FFFFFF !important;
    }
    div[data-testid="stFormSubmitButton"] button:hover {
        background: linear-gradient(135deg, #0D47A1 0%, #1D4ED8 100%) !important;
        box-shadow: 0 8px 22px rgba(13, 71, 161, 0.38) !important;
        transform: translateY(-1px);
    }

    /* ============================================================
       DARK METRIC CARD FOR PREDICTED FINAL GRADE (G3)
       ============================================================ */
    div[data-testid="stMetric"] {
        background: linear-gradient(135deg, #0A192F 0%, #112240 100%) !important;
        border: 1.5px solid #000000 !important;
        border-left: 6px solid #2563EB !important;
        border-radius: 12px !important;
        padding: 1.4rem 1.6rem !important;
        box-shadow: 0 8px 20px rgba(10, 25, 47, 0.2) !important;
    }
    div[data-testid="stMetricLabel"] p,
    div[data-testid="stMetricLabel"] div {
        color: #93C5FD !important;
        -webkit-text-fill-color: #93C5FD !important;
        font-weight: 700 !important;
        font-size: 0.95rem !important;
    }
    div[data-testid="stMetricValue"] div {
        color: #FFFFFF !important;
        -webkit-text-fill-color: #FFFFFF !important;
        font-weight: 800 !important;
        font-size: 2.1rem !important;
    }
</style>
""", unsafe_allow_html=True)

# --------------------------------
# 4. Load Saved Models and Files
# --------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

@st.cache_resource
def load_models():
    reg = joblib.load(os.path.join(BASE_DIR, "regression_model.pkl"))
    clf = joblib.load(os.path.join(BASE_DIR, "classification_model.pkl"))
    cols = joblib.load(os.path.join(BASE_DIR, "feature_columns.pkl"))
    return reg, clf, cols

@st.cache_data
def load_data():
    return pd.read_csv(os.path.join(BASE_DIR, "student-mat.csv"), sep=";")

reg_model, class_model, feature_columns = load_models()
data = load_data()

# --------------------------------
# 5. Prediction Function
# --------------------------------

def predict_student(input_dict):
    input_columns = [col for col in data.columns if col != "G3"]
    ordered_data = {col: input_dict[col] for col in input_columns}

    student = pd.DataFrame([ordered_data])

    student = pd.get_dummies(
        student,
        drop_first=True,
        dtype=int
    )

    student = student.reindex(
        columns=feature_columns,
        fill_value=0
    )

    marks = reg_model.predict(student)[0]
    result = class_model.predict(student)[0]
    status = "PASS" if result == 1 else "FAIL"

    return float(marks), status


# --------------------------------
# 6. Helper to Render Single Field with Full Form & Placeholder
# --------------------------------

def render_field(column, user_inputs):
    full_label = COLUMN_FULL_NAMES.get(column, column)
    help_text = FIELD_HELP_TEXT.get(column, f"Select or enter {full_label.lower()}")

    if data[column].dtype == "object":
        options = sorted(data[column].dropna().unique().tolist())
        user_inputs[column] = st.selectbox(
            label=full_label,
            options=options,
            format_func=format_option_label,
            placeholder=f"Select {full_label}",
            help=help_text,
            key=f"input_{column}"
        )
    else:
        minimum = int(data[column].min())
        maximum = int(data[column].max())
        default = int(data[column].median())
        user_inputs[column] = st.number_input(
            label=full_label,
            min_value=minimum,
            max_value=maximum,
            value=default,
            step=1,
            placeholder=f"Enter {full_label} ({minimum}–{maximum})",
            help=help_text,
            key=f"input_{column}"
        )

def section_banner(title, subtitle):
    st.markdown(f"""
    <div class="form-section-header">
        <p class="form-section-title">{title}</p>
        <p class="form-section-sub">{subtitle}</p>
    </div>
    """, unsafe_allow_html=True)

# --------------------------------
# 7. Application Interface
# --------------------------------

st.markdown("""
<div class="top-navbar">
    <div class="brand-logo">🎓 EduPredict Analytics</div>
    <div class="brand-badge">ML Predictive Portal</div>
</div>

<div class="hero-banner">
    <h1>Student Performance Prediction System</h1>
    <p>Enter structured academic records, family context, and lifestyle metrics below to generate an instant final grade forecast and Pass/Fail evaluation.</p>
</div>
""", unsafe_allow_html=True)

# --------------------------------
# 8. Professional Structured Form
# --------------------------------

user_inputs = {}
expected_columns = [col for col in data.columns if col != "G3"]

with st.form("student_form"):

    # --- SECTION 1: ACADEMIC METRICS & PRIOR GRADES ---
    section_banner(
        "1. Academic Record & Prior Grades",
        "Core examination scores, study routine, attendance, and educational support"
    )
    row1 = st.columns(4, gap="medium")
    for col_widget, col_name in zip(row1, ["G1", "G2", "studytime", "failures"]):
        with col_widget:
            render_field(col_name, user_inputs)

    row2 = st.columns(4, gap="medium")
    for col_widget, col_name in zip(row2, ["absences", "schoolsup", "paid", "higher"]):
        with col_widget:
            render_field(col_name, user_inputs)

    st.markdown("<hr style='border: none; border-top: 1px solid #E2E8F0; margin: 1.5rem 0;'>", unsafe_allow_html=True)

    # --- SECTION 2: STUDENT DEMOGRAPHICS ---
    section_banner(
        "2. Student Demographics",
        "Institution enrollment, age, gender, and residential classification"
    )
    row3 = st.columns(4, gap="medium")
    for col_widget, col_name in zip(row3, ["school", "sex", "age", "address"]):
        with col_widget:
            render_field(col_name, user_inputs)

    st.markdown("<hr style='border: none; border-top: 1px solid #E2E8F0; margin: 1.5rem 0;'>", unsafe_allow_html=True)

    # --- SECTION 3: FAMILY BACKGROUND & GUARDIANSHIP ---
    section_banner(
        "3. Family Background & Home Support",
        "Household structure, parental education, occupation, and family relationship quality"
    )
    row4 = st.columns(4, gap="medium")
    for col_widget, col_name in zip(row4, ["famsize", "Pstatus", "guardian", "famrel"]):
        with col_widget:
            render_field(col_name, user_inputs)

    row5 = st.columns(4, gap="medium")
    for col_widget, col_name in zip(row5, ["Medu", "Fedu", "Mjob", "Fjob"]):
        with col_widget:
            render_field(col_name, user_inputs)

    row6 = st.columns([1, 3], gap="medium")
    with row6[0]:
        render_field("famsup", user_inputs)

    st.markdown("<hr style='border: none; border-top: 1px solid #E2E8F0; margin: 1.5rem 0;'>", unsafe_allow_html=True)

    # --- SECTION 4: LIFESTYLE, COMMUTE & SOCIAL HABITS ---
    section_banner(
        "4. Lifestyle, Commute & Social Factors",
        "School choice motivation, travel time, extracurriculars, internet access, and wellness"
    )
    row7 = st.columns(4, gap="medium")
    for col_widget, col_name in zip(row7, ["reason", "traveltime", "internet", "nursery"]):
        with col_widget:
            render_field(col_name, user_inputs)

    row8 = st.columns(4, gap="medium")
    for col_widget, col_name in zip(row8, ["activities", "romantic", "freetime", "goout"]):
        with col_widget:
            render_field(col_name, user_inputs)

    row9 = st.columns(4, gap="medium")
    for col_widget, col_name in zip(row9[:3], ["Dalc", "Walc", "health"]):
        with col_widget:
            render_field(col_name, user_inputs)

    # Safety fallback in case custom CSV has any extra columns
    for col_name in expected_columns:
        if col_name not in user_inputs:
            render_field(col_name, user_inputs)

    st.markdown("<br>", unsafe_allow_html=True)
    submit = st.form_submit_button(
        "Generate Performance Prediction",
        use_container_width=True
    )


# --------------------------------
# 9. Display Prediction Results
# --------------------------------

if submit:

    try:

        marks, result = predict_student(user_inputs)

        st.markdown("<br>", unsafe_allow_html=True)
        st.subheader("Evaluation Summary")

        res_col1, res_col2 = st.columns([1, 2], gap="large")

        with res_col1:
            st.metric(
                label="Predicted Final Grade (G3)",
                value=f"{marks:.2f} / 20"
            )

        with res_col2:
            if result == "PASS":
                st.success("### Status: PASS 🎉\nThe student is projected to meet the academic passing standard based on the current profile.")
            else:
                st.error("### Status: FAIL ⚠️\nThe student is projected to fall below the passing standard and may require academic support.")

    except Exception as e:

        st.error(f"Prediction Error: {e}")
