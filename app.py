import streamlit as st
import pandas as pd
import joblib

# -------------------------------
# 1. Page Configuration
# -------------------------------
st.set_page_config(
    page_title="Student Performance Predictor",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------------------
# 2. White & Blue Theme + Stepper-Only CSS
# -------------------------------
st.markdown("""
    <style>
    /* Main White & Soft Blue Background */
    .stApp {
        background-color: #F8FAFC;
        color: #0F172A;
    }

    /* Sidebar Styling */
    section[data-testid="stSidebar"] {
        background-color: #FFFFFF;
        border-right: 1px solid #DBEAFE;
    }

    /* Top Header Banner */
    .hero-banner {
        background: linear-gradient(135deg, #1E3A8A 0%, #2563EB 100%);
        color: #FFFFFF;
        padding: 1.75rem 2rem;
        border-radius: 12px;
        margin-bottom: 1.5rem;
        box-shadow: 0 4px 14px rgba(37, 99, 235, 0.15);
    }
    .hero-banner h1 {
        color: #FFFFFF !important;
        margin: 0;
        font-size: 1.9rem;
        font-weight: 700;
    }
    .hero-banner p {
        color: #DBEAFE;
        margin: 0.4rem 0 0 0;
        font-size: 1rem;
    }

    /* White Card Containers */
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #FFFFFF;
        border: 1px solid #BFDBFE !important;
        border-radius: 12px;
        padding: 1rem;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
    }

    /* Primary Blue Buttons */
    button[kind="primary"] {
        background-color: #2563EB !important;
        border-color: #2563EB !important;
        color: #FFFFFF !important;
        font-weight: 600 !important;
        border-radius: 8px !important;
    }
    button[kind="primary"]:hover {
        background-color: #1D4ED8 !important;
        border-color: #1D4ED8 !important;
    }

    /* Secondary Outline Buttons */
    button[kind="secondary"] {
        background-color: #FFFFFF !important;
        border: 1px solid #93C5FD !important;
        color: #1D4ED8 !important;
        font-weight: 600 !important;
        border-radius: 8px !important;
    }
    button[kind="secondary"]:hover {
        background-color: #EFF6FF !important;
    }

    /* Disable manual text typing in Number Input: force + and - buttons only */
    div[data-testid="stNumberInput"] input {
        pointer-events: none !important;
        user-select: none !important;
        background-color: #F8FAFC !important;
        color: #1E3A8A !important;
        font-weight: 700 !important;
        text-align: center !important;
    }
    div[data-testid="stNumberInput"] button {
        background-color: #EFF6FF !important;
        color: #1D4ED8 !important;
        border-color: #BFDBFE !important;
    }
    div[data-testid="stNumberInput"] button:hover {
        background-color: #2563EB !important;
        color: #FFFFFF !important;
    }

    /* Metric Cards */
    div[data-testid="stMetric"] {
        background-color: #EFF6FF;
        border: 1px solid #BFDBFE;
        padding: 16px;
        border-radius: 10px;
    }
    div[data-testid="stMetricValue"] {
        color: #1E3A8A !important;
    }

    /* Step Indicator Pills */
    .step-bar {
        display: flex;
        gap: 10px;
        margin-bottom: 1.25rem;
        flex-wrap: wrap;
    }
    .step-pill {
        flex: 1;
        min-width: 160px;
        padding: 10px 14px;
        border-radius: 8px;
        font-size: 0.9rem;
        font-weight: 600;
        text-align: center;
        border: 1px solid #CBD5E1;
        background-color: #FFFFFF;
        color: #64748B;
    }
    .step-pill.active {
        background-color: #2563EB;
        border-color: #2563EB;
        color: #FFFFFF;
        box-shadow: 0 2px 6px rgba(37, 99, 235, 0.25);
    }
    .step-pill.done {
        background-color: #EFF6FF;
        border-color: #93C5FD;
        color: #1D4ED8;
    }
    </style>
""", unsafe_allow_html=True)

# -------------------------------
# 3. Cached Resource Loading
# -------------------------------
@st.cache_resource
def load_models():
    reg = joblib.load("regression_model.pkl")
    clf = joblib.load("classification_model.pkl")
    cols = joblib.load("feature_columns.pkl")
    return reg, clf, cols

@st.cache_data
def load_data():
    return pd.read_csv("student-mat.csv", sep=";")

try:
    reg_model, class_model, feature_columns = load_models()
    data = load_data()
except FileNotFoundError as e:
    st.error(f"Required model or dataset file missing: {e}")
    st.stop()

# -------------------------------
# 4. Field Metadata & Step Groups
# -------------------------------
FIELD_INFO = {
    "school": ("School", "GP: Gabriel Pereira or MS: Mousinho da Silveira"),
    "sex": ("Sex", "F: Female or M: Male"),
    "age": ("Age", "Student's age in years"),
    "address": ("Home Address Type", "U: Urban or R: Rural"),
    "famsize": ("Family Size", "LE3: <= 3 members or GT3: > 3 members"),
    "Pstatus": ("Parent Cohabitation Status", "T: Living together or A: Living apart"),
    "Medu": ("Mother's Education", "0: none, 1: 4th grade, 2: 5th-9th, 3: secondary, 4: higher"),
    "Fedu": ("Father's Education", "0: none, 1: 4th grade, 2: 5th-9th, 3: secondary, 4: higher"),
    "Mjob": ("Mother's Job", "Occupation category"),
    "Fjob": ("Father's Job", "Occupation category"),
    "reason": ("Reason for Choosing School", "Close to home, reputation, course preference, or other"),
    "guardian": ("Primary Guardian", "Mother, father, or other"),
    "traveltime": ("Home-to-School Travel Time", "1: <15 min, 2: 15-30 min, 3: 30m-1h, 4: >1h"),
    "studytime": ("Weekly Study Time", "1: <2 hrs, 2: 2-5 hrs, 3: 5-10 hrs, 4: >10 hrs"),
    "failures": ("Past Class Failures", "Number of past failed classes"),
    "schoolsup": ("Extra School Support", "Extra educational support from school"),
    "famsup": ("Family Educational Support", "Academic support from family"),
    "paid": ("Extra Paid Classes", "Extra paid classes in the subject"),
    "activities": ("Extracurricular Activities", "Participates in extracurricular activities"),
    "nursery": ("Attended Nursery School", "Attended nursery school"),
    "higher": ("Pursues Higher Education", "Plans to take higher education"),
    "internet": ("Home Internet Access", "Internet access available at home"),
    "romantic": ("In a Romantic Relationship", "Currently in a romantic relationship"),
    "famrel": ("Family Relationship Quality", "Scale: 1 (very bad) to 5 (excellent)"),
    "freetime": ("Free Time After School", "Scale: 1 (very low) to 5 (very high)"),
    "goout": ("Going Out with Friends", "Scale: 1 (very low) to 5 (very high)"),
    "Dalc": ("Workday Alcohol Consumption", "Scale: 1 (very low) to 5 (very high)"),
    "Walc": ("Weekend Alcohol Consumption", "Scale: 1 (very low) to 5 (very high)"),
    "health": ("Current Health Status", "Scale: 1 (very bad) to 5 (very good)"),
    "absences": ("School Absences", "Total number of school absences"),
    "G1": ("First Period Grade (G1)", "Score from 0 to 20"),
    "G2": ("Second Period Grade (G2)", "Score from 0 to 20"),
}

STEPS = [
    (
        "Step 1: Demographics & Family",
        "Basic student profile, parental education, and household details.",
        ["school", "sex", "age", "address", "famsize", "Pstatus", "Medu", "Fedu", "Mjob", "Fjob", "guardian", "famrel"]
    ),
    (
        "Step 2: Academic & Support",
        "Study habits, attendance, school support, and educational goals.",
        ["reason", "traveltime", "studytime", "failures", "schoolsup", "famsup", "paid", "nursery", "higher", "absences"]
    ),
    (
        "Step 3: Lifestyle & Habits",
        "Daily routines, social activities, connectivity, and health indicators.",
        ["activities", "internet", "romantic", "freetime", "goout", "Dalc", "Walc", "health"]
    ),
    (
        "Step 4: Prior Grades",
        "Enter first and second period grades using + / - buttons, then run prediction.",
        ["G1", "G2"]
    )
]

# Include any extra columns present in CSV automatically in Step 3
grouped_set = {c for _, _, cols in STEPS for c in cols}
extra_cols = [c for c in data.columns if c not in grouped_set and c != "G3"]
if extra_cols:
    STEPS[2][2].extend(extra_cols)

# -------------------------------
# 5. Session State Initialization
# -------------------------------
if "current_step" not in st.session_state:
    st.session_state.current_step = 0

if "form_values" not in st.session_state:
    defaults = {}
    for col in data.columns:
        if col == "G3":
            continue
        if data[col].dtype == "object":
            defaults[col] = "Select an option"
        else:
            # Initialize numerical fields to dataset median so + and - work immediately
            defaults[col] = int(data[col].median())
    st.session_state.form_values = defaults

if "prediction_ready" not in st.session_state:
    st.session_state.prediction_ready = False

# -------------------------------
# 6. Sidebar Navigation & Guide
# -------------------------------
with st.sidebar:
    st.markdown("### 🎓 Academic Analytics")
    st.caption("Student Final Grade & Outcome Forecasting")
    st.divider()

    st.markdown("**Wizard Progress**")
    for idx, (step_title, _, _) in enumerate(STEPS):
        prefix = "✅" if idx < st.session_state.current_step else ("🔵" if idx == st.session_state.current_step else "⚪")
        st.markdown(f"{prefix} {step_title}")

    st.divider()
    st.info("Use the **+** and **−** buttons to adjust numerical values.")

    if st.button("Reset All Fields", use_container_width=True):
        for col in data.columns:
            if col == "G3":
                continue
            st.session_state.form_values[col] = (
                "Select an option" if data[col].dtype == "object" else int(data[col].median())
            )
        st.session_state.current_step = 0
        st.session_state.prediction_ready = False
        st.rerun()

# -------------------------------
# 7. Hero Banner & Step Bar
# -------------------------------
st.markdown("""
    <div class="hero-banner">
        <h1>🎓 Student Performance Prediction System</h1>
        <p>Complete each section step-by-step to forecast final mathematics marks (G3) and Pass/Fail status.</p>
    </div>
""", unsafe_allow_html=True)

# Visual Step Indicator Bar
step_html = '<div class="step-bar">'
for idx, (title, _, _) in enumerate(STEPS):
    css_class = "step-pill active" if idx == st.session_state.current_step else (
        "step-pill done" if idx < st.session_state.current_step else "step-pill"
    )
    step_html += f'<div class="{css_class}">{title}</div>'
step_html += "</div>"
st.markdown(step_html, unsafe_allow_html=True)

# -------------------------------
# 8. Active Step Card & Inputs
# -------------------------------
step_idx = st.session_state.current_step
step_title, step_desc, step_cols = STEPS[step_idx]

with st.container(border=True):
    st.subheader(step_title)
    st.caption(step_desc)
    st.divider()

    valid_cols = [c for c in step_cols if c in data.columns and c != "G3"]
    cols_per_row = 2 if step_idx == 3 else 3
    grid = st.columns(cols_per_row)

    for i, col_name in enumerate(valid_cols):
        label, desc = FIELD_INFO.get(col_name, (col_name, ""))
        display_label = f"{label} ({col_name})" if label != col_name else col_name

        with grid[i % cols_per_row]:
            if data[col_name].dtype == "object":
                options = ["Select an option"] + sorted(data[col_name].dropna().unique().tolist())
                current_val = st.session_state.form_values.get(col_name, "Select an option")
                idx_val = options.index(current_val) if current_val in options else 0

                selected = st.selectbox(
                    display_label,
                    options=options,
                    index=idx_val,
                    help=desc,
                    key=f"widget_{col_name}"
                )
                st.session_state.form_values[col_name] = selected

            else:
                minimum = int(data[col_name].min())
                maximum = int(data[col_name].max())
                current_num = int(st.session_state.form_values.get(col_name, minimum))
                current_num = max(minimum, min(maximum, current_num))

                updated_num = st.number_input(
                    display_label,
                    min_value=minimum,
                    max_value=maximum,
                    value=current_num,
                    step=1,
                    help=f"{desc} (Range: {minimum} to {maximum})",
                    key=f"widget_{col_name}"
                )
                st.session_state.form_values[col_name] = int(updated_num)
                st.caption(f"Use **−** / **+** buttons (Valid: {minimum} to {maximum})")

    st.divider()

    # -------------------------------
    # 9. Step Navigation Buttons
    # -------------------------------
    nav_left, nav_spacer, nav_right = st.columns([1.2, 2.6, 1.4])

    with nav_left:
        if step_idx > 0:
            if st.button("← Previous", type="secondary", use_container_width=True):
                st.session_state.current_step -= 1
                st.session_state.prediction_ready = False
                st.rerun()

    with nav_right:
        # Pages 1, 2, and 3 -> "Next" button
        if step_idx < len(STEPS) - 1:
            if st.button("Next →", type="primary", use_container_width=True):
                missing_in_step = [
                    c for c in valid_cols
                    if st.session_state.form_values.get(c) == "Select an option"
                ]
                if missing_in_step:
                    missing_names = ", ".join([FIELD_INFO.get(c, (c,))[0] for c in missing_in_step])
                    st.warning(f"Please select an option for: **{missing_names}** before moving to the next page.")
                else:
                    st.session_state.current_step += 1
                    st.rerun()

        # Last Page (Prior Grades) -> "Predict Performance" button
        else:
            if st.button("Predict Performance", type="primary", use_container_width=True):
                all_missing = [
                    col for col, val in st.session_state.form_values.items()
                    if val is None or val == "Select an option"
                ]
                if all_missing:
                    missing_names = ", ".join([FIELD_INFO.get(c, (c,))[0] for c in all_missing])
                    st.warning(f"Incomplete fields found in earlier steps: **{missing_names}**")
                else:
                    st.session_state.prediction_ready = True

# -------------------------------
# 10. Prediction Results (Shown on Final Page)
# -------------------------------
if st.session_state.prediction_ready and st.session_state.current_step == len(STEPS) - 1:
    student = pd.DataFrame([st.session_state.form_values])

    categorical_columns = (
        data.drop(columns=["G3"])
        .select_dtypes(include="object")
        .columns
    )

    for column in categorical_columns:
        categories = sorted(data[column].dropna().unique().tolist())
        student[column] = pd.Categorical(student[column], categories=categories)

    student = pd.get_dummies(student, drop_first=True, dtype=int)
    student = student.reindex(columns=feature_columns, fill_value=0)

    marks = float(reg_model.predict(student)[0])
    marks_clamped = max(0.0, min(20.0, marks))
    result = int(class_model.predict(student)[0])

    st.markdown("### 📊 Prediction Results")
    with st.container(border=True):
        m1, m2, m3 = st.columns(3)

        with m1:
            st.metric("Predicted Final Marks (G3)", f"{marks_clamped:.2f} / 20")

        with m2:
            st.metric("Percentage Equivalent", f"{(marks_clamped / 20.0) * 100:.1f}%")

        with m3:
            st.metric("Final Status", "PASS" if result == 1 else "FAIL")

        st.progress(marks_clamped / 20.0, text=f"Score Progress: {marks_clamped:.2f} out of 20.00")

        if result == 1:
            st.success("✅ **PASS** — The student is projected to pass based on the entered profile and prior grades.")
        else:
            st.error("❌ **FAIL** — The student is projected to fail. Academic support or tutoring is recommended.")
