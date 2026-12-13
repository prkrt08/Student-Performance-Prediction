import streamlit as st
import pandas as pd
import joblib

# -------------------------------
# 1. Page Configuration & Styling
# -------------------------------
st.set_page_config(
    page_title="Student Performance Predictor",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Subtle custom CSS for cleaner cards and spacing
st.markdown("""
    <style>
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
    div[data-testid="stMetric"] {
        background-color: rgba(128, 128, 128, 0.08);
        border: 1px solid rgba(128, 128, 128, 0.2);
        padding: 15px;
        border-radius: 10px;
    }
    </style>
""", unsafe_allow_html=True)

# -------------------------------
# 2. Cached Resource Loading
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
# 3. Field Metadata (UCI Student Dataset)
# -------------------------------
FIELD_INFO = {
    "school": ("School", "Student's school ('GP' - Gabriel Pereira or 'MS' - Mousinho da Silveira)"),
    "sex": ("Sex", "Student's sex ('F' - female or 'M' - male)"),
    "age": ("Age", "Student's age in years"),
    "address": ("Home Address Type", "'U' - Urban or 'R' - Rural"),
    "famsize": ("Family Size", "'LE3' - less or equal to 3 or 'GT3' - greater than 3"),
    "Pstatus": ("Parent Cohabitation Status", "'T' - living together or 'A' - apart"),
    "Medu": ("Mother's Education", "0: none, 1: primary (4th), 2: 5th-9th, 3: secondary, 4: higher"),
    "Fedu": ("Father's Education", "0: none, 1: primary (4th), 2: 5th-9th, 3: secondary, 4: higher"),
    "Mjob": ("Mother's Job", "Nominal occupation category"),
    "Fjob": ("Father's Job", "Nominal occupation category"),
    "reason": ("Reason to Choose School", "Close to home, reputation, course preference, or other"),
    "guardian": ("Student's Guardian", "Mother, father, or other"),
    "traveltime": ("Home to School Travel Time", "1: <15 min, 2: 15-30 min, 3: 30 min-1 hr, 4: >1 hr"),
    "studytime": ("Weekly Study Time", "1: <2 hrs, 2: 2-5 hrs, 3: 5-10 hrs, 4: >10 hrs"),
    "failures": ("Past Class Failures", "Number of past class failures (n if 1<=n<3, else 4)"),
    "schoolsup": ("Extra Educational Support", "Extra school educational support (yes/no)"),
    "famsup": ("Family Educational Support", "Family educational support (yes/no)"),
    "paid": ("Extra Paid Classes", "Extra paid classes within the course subject (yes/no)"),
    "activities": ("Extracurricular Activities", "Participates in extracurricular activities (yes/no)"),
    "nursery": ("Attended Nursery School", "Attended nursery school (yes/no)"),
    "higher": ("Wants Higher Education", "Wants to take higher education (yes/no)"),
    "internet": ("Internet Access at Home", "Internet access at home (yes/no)"),
    "romantic": ("In a Romantic Relationship", "With a romantic relationship (yes/no)"),
    "famrel": ("Quality of Family Relationships", "Scale from 1 (very bad) to 5 (excellent)"),
    "freetime": ("Free Time After School", "Scale from 1 (very low) to 5 (very high)"),
    "goout": ("Going Out with Friends", "Scale from 1 (very low) to 5 (very high)"),
    "Dalc": ("Workday Alcohol Consumption", "Scale from 1 (very low) to 5 (very high)"),
    "Walc": ("Weekend Alcohol Consumption", "Scale from 1 (very low) to 5 (very high)"),
    "health": ("Current Health Status", "Scale from 1 (very bad) to 5 (very good)"),
    "absences": ("School Absences", "Number of school absences"),
    "G1": ("First Period Grade (G1)", "Grade from 0 to 20"),
    "G2": ("Second Period Grade (G2)", "Grade from 0 to 20"),
}

GROUPS = {
    "👤 Demographics & Family": [
        "school", "sex", "age", "address", "famsize", "Pstatus",
        "Medu", "Fedu", "Mjob", "Fjob", "guardian", "famrel"
    ],
    "📚 Academic & Support": [
        "reason", "traveltime", "studytime", "failures", "schoolsup",
        "famsup", "paid", "nursery", "higher", "absences"
    ],
    "🎯 Lifestyle & Habits": [
        "activities", "internet", "romantic", "freetime",
        "goout", "Dalc", "Walc", "health"
    ],
    "📝 Prior Grades": [
        "G1", "G2"
    ]
}

# -------------------------------
# 4. Sidebar Overview
# -------------------------------
with st.sidebar:
    st.header("🎓 About This System")
    st.markdown(
        "This tool uses machine learning models trained on student academic, "
        "demographic, and behavioral records to estimate final mathematics performance (**G3**)."
    )
    st.divider()
    st.subheader("How to Use")
    st.markdown("""
    1. Navigate through the **4 category tabs**.
    2. Complete every field (hover over `?` icons for scale definitions).
    3. Click **Predict Performance** at the bottom.
    """)
    st.divider()
    st.caption(f"Dataset Reference: {len(data)} student records | {len(data.columns)-1} input features")

# -------------------------------
# 5. Main Header
# -------------------------------
st.title("🎓 Student Performance Prediction System")
st.markdown("Complete the student profile across all four sections below to forecast final marks and pass/fail outcome.")

# -------------------------------
# 6. Helper Renderer for Inputs
# -------------------------------
input_data = {}

def render_field(col_name):
    label, desc = FIELD_INFO.get(col_name, (col_name, ""))
    display_label = f"{label} ({col_name})" if label != col_name else col_name

    if data[col_name].dtype == "object":
        options = sorted(data[col_name].dropna().unique().tolist())
        input_data[col_name] = st.selectbox(
            display_label,
            options=["Select an option"] + options,
            index=0,
            help=desc,
            key=f"input_{col_name}"
        )
    else:
        minimum = int(data[col_name].min())
        maximum = int(data[col_name].max())
        input_data[col_name] = st.number_input(
            display_label,
            min_value=minimum,
            max_value=maximum,
            value=None,
            step=1,
            placeholder=f"{minimum} – {maximum}",
            help=f"{desc} | Valid range: {minimum} to {maximum}",
            key=f"input_{col_name}"
        )

# -------------------------------
# 7. Tabbed Input Form
# -------------------------------
with st.form("student_form"):
    tabs = st.tabs(list(GROUPS.keys()))

    for tab, (group_name, cols_list) in zip(tabs, GROUPS.items()):
        with tab:
            # Ensure any extra columns in CSV not listed in GROUPS still get rendered safely
            valid_cols = [c for c in cols_list if c in data.columns and c != "G3"]
            grid_cols = st.columns(3)
            for idx, column in enumerate(valid_cols):
                with grid_cols[idx % 3]:
                    render_field(column)

    # Catch-all for any custom columns in your CSV that weren't in GROUPS
    grouped_set = {c for cols in GROUPS.values() for c in cols}
    remaining_cols = [c for c in data.columns if c not in grouped_set and c != "G3"]
    if remaining_cols:
        st.markdown("#### Additional Fields")
        extra_grid = st.columns(3)
        for idx, column in enumerate(remaining_cols):
            with extra_grid[idx % 3]:
                render_field(column)

    st.divider()
    submit = st.form_submit_button(
        "🚀 Predict Performance",
        type="primary",
        use_container_width=True
    )

# -------------------------------
# 8. Validation & Prediction
# -------------------------------
if submit:
    empty_fields = [
        column
        for column, value in input_data.items()
        if value is None or value == "Select an option"
    ]

    if empty_fields:
        readable_missing = [
            f"{FIELD_INFO.get(col, (col,))[0]} (`{col}`)" for col in empty_fields
        ]
        st.warning(f"⚠️ Please complete all **{len(empty_fields)}** remaining field(s) before running a prediction:")
        st.markdown("\n".join([f"- {item}" for item in readable_missing]))

    else:
        # Prepare DataFrame matching training pipeline
        student = pd.DataFrame([input_data])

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

        # Predict
        marks = float(reg_model.predict(student)[0])
        marks_clamped = max(0.0, min(20.0, marks))
        result = int(class_model.predict(student)[0])

        # -------------------------------
        # 9. Executive Results Display
        # -------------------------------
        st.divider()
        st.subheader("📊 Prediction Results")

        with st.container(border=True):
            res_col1, res_col2, res_col3 = st.columns(3)

            with res_col1:
                st.metric(
                    label="Predicted Final Grade (G3)",
                    value=f"{marks_clamped:.2f} / 20"
                )

            with res_col2:
                percentage = (marks_clamped / 20.0) * 100
                st.metric(
                    label="Percentage Score",
                    value=f"{percentage:.1f}%"
                )

            with res_col3:
                status_text = "PASS ✅" if result == 1 else "FAIL ❌"
                st.metric(
                    label="Classification Outcome",
                    value=status_text
                )

            st.progress(marks_clamped / 20.0, text=f"Score Scale: {marks_clamped:.2f} out of 20.00")

            if result == 1:
                st.success("The model predicts this student is on track to **PASS** the course.")
            else:
                st.error("The model predicts this student is at risk of **FAILING** the course. Early academic intervention is recommended.")
