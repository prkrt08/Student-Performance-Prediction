
import streamlit as st
import pandas as pd
import joblib


# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="EduMetric | Student Performance",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# 2. PROFESSIONAL WEBSITE DESIGN
# =========================================================

st.markdown("""
<style>

/* GLOBAL DESIGN */

.stApp {
    background: #f4f7fc !important;
    color: #172b4d !important;
}

.block-container {
    max-width: 1380px;
    padding: 2rem 2.5rem;
}

/* Hide Streamlit top header */

[data-testid="stHeader"] {
    display: none !important;
}

[data-testid="stToolbar"],
[data-testid="stDecoration"],
#MainMenu {
    display: none !important;
}


/* SIDEBAR */

[data-testid="stSidebar"] {
    background: #ffffff !important;
    border-right: 1px solid #dce4ef !important;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #243b5a !important;
}

.sidebar-brand {
    background: linear-gradient(135deg, #123b70, #2878d0);
    border-radius: 15px;
    padding: 20px 16px;
    margin-bottom: 25px;
}

.sidebar-brand-title {
    color: #ffffff !important;
    font-size: 24px;
    font-weight: 800;
}

.sidebar-brand-subtitle {
    color: #ffffff !important;
    opacity: 0.95;
    font-size: 11px;
    margin-top: 7px;
    letter-spacing: 1px;
}

.sidebar-heading {
    color: #52657e !important;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 1px;
    margin-top: 23px;
    margin-bottom: 10px;
}

.sidebar-nav {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 12px;
    margin: 5px 0;
    border-radius: 9px;
    color: #344966 !important;
    font-size: 13px;
    font-weight: 650;
}

.sidebar-nav-active {
    background: #eaf2ff;
    color: #1559a8 !important;
    border-left: 3px solid #1769d2;
}

.sidebar-info {
    background: #f5f8fd;
    border: 1px solid #dce5f1;
    padding: 14px;
    border-radius: 11px;
    margin-top: 10px;
}

.sidebar-info-title {
    color: #173f70 !important;
    font-size: 13px;
    font-weight: 750;
    margin-bottom: 8px;
}

.sidebar-info-text {
    color: #40536f !important;
    font-size: 12px;
    line-height: 1.9;
}

.sidebar-footer {
    border-top: 1px solid #e0e7f0;
    margin-top: 25px;
    padding-top: 17px;
    color: #52657e !important;
    font-size: 12px;
    line-height: 1.8;
}


/* MAIN HEADER */

.header-box {
    background: linear-gradient(120deg, #123b70, #2878d0);
    padding: 36px;
    border-radius: 18px;
    margin-bottom: 26px;
    box-shadow: 0 8px 25px rgba(25, 77, 140, 0.12);
}

.header-box h1 {
    color: #ffffff !important;
    font-size: 34px;
    font-weight: 800;
    margin: 0 0 12px 0;
}

.header-box p {
    color: #ffffff !important;
    font-size: 15px;
    margin: 0;
    line-height: 1.7;
}


/* PAGE HEADINGS */

.page-heading {
    color: #173f70 !important;
    font-size: 25px;
    font-weight: 800;
    margin-top: 28px;
    margin-bottom: 6px;
}

.page-description {
    color: #40536f !important;
    font-size: 14px;
    margin-bottom: 22px;
}

.section-heading {
    color: #173f70 !important;
    font-size: 19px;
    font-weight: 750;
}

.section-description {
    color: #52657e !important;
    font-size: 13px;
    margin-bottom: 18px;
}


/* WHITE SECTION BOXES */

[data-testid="stVerticalBlockBorderWrapper"] {
    background: #ffffff !important;
    border: 1px solid #dce5f1 !important;
    border-radius: 14px !important;
    padding: 14px !important;
    box-shadow: 0 3px 12px rgba(25, 50, 90, 0.035);
}


/* DROPDOWN LABELS */

.stSelectbox label,
.stNumberInput label {
    color: #172b4d !important;
    font-size: 13px !important;
    font-weight: 700 !important;
}


/* =========================================================
   COMPLETELY TRANSPARENT SELECT BOXES
   ========================================================= */

/* Main dropdown box */

.stSelectbox div[data-baseweb="select"] > div,
.stSelectbox div[data-baseweb="select"] > div:hover,
.stSelectbox div[data-baseweb="select"] > div:focus,
.stSelectbox div[data-baseweb="select"] > div:focus-within {

    background: transparent !important;
    background-color: transparent !important;

    border: 1px solid #cbd5e1 !important;

    box-shadow: none !important;
}

/* Selected value and placeholder text */

.stSelectbox div[data-baseweb="select"] *,
.stSelectbox div[data-baseweb="select"] input {

    background: transparent !important;
    background-color: transparent !important;

    color: #111827 !important;
    -webkit-text-fill-color: #111827 !important;

    box-shadow: none !important;
}

/* Dropdown popup container */

div[data-baseweb="popover"],
div[data-baseweb="popover"] > div,
div[data-baseweb="popover"] > div > div,
div[data-baseweb="menu"],
div[data-baseweb="popover"] [role="listbox"],
ul[role="listbox"] {

    background: transparent !important;
    background-color: transparent !important;

    box-shadow: none !important;
}

/* All dropdown options */

div[data-baseweb="popover"] [role="option"],
div[data-baseweb="popover"] [role="option"]:hover,
div[data-baseweb="popover"] [role="option"]:focus,
div[data-baseweb="popover"] [role="option"][aria-selected="true"],
[role="option"] {

    background: transparent !important;
    background-color: transparent !important;

    color: #111827 !important;
    -webkit-text-fill-color: #111827 !important;

    box-shadow: none !important;
}

/* Dropdown option text */

div[data-baseweb="popover"] [role="option"] * {

    background: transparent !important;
    color: #111827 !important;
}

/* Dropdown arrow */

.stSelectbox svg {

    background: transparent !important;

    color: #111827 !important;
    fill: #111827 !important;
}

/* Remove focus highlight */

.stSelectbox [data-baseweb="select"]:focus-within {

    box-shadow: none !important;
}


/* =========================================================
   NUMERICAL INPUTS
   ========================================================= */

.stNumberInput input {

    background: #ffffff !important;

    color: #111827 !important;
    -webkit-text-fill-color: #111827 !important;

    border: 1px solid #cbd5e1 !important;
    border-radius: 8px !important;

    min-height: 43px;

    user-select: text !important;
    pointer-events: auto !important;
    caret-color: auto !important;
}

/* PLUS AND MINUS BUTTONS */

.stNumberInput button {

    background: #ffffff !important;

    color: #111827 !important;

    border: 1px solid #cbd5e1 !important;

    pointer-events: auto !important;
    cursor: pointer !important;
}

.stNumberInput button:hover {
    background: #edf3fb !important;
}

.stNumberInput button svg {

    color: #111827 !important;
    fill: #111827 !important;
}


/* HELP TEXT AND CAPTIONS */

[data-testid="stCaptionContainer"],
.stCaption {

    color: #40536f !important;
    font-size: 12px !important;
}


/* OVERVIEW CARDS */

.info-card {

    background: #ffffff;

    border: 1px solid #dce5f1;
    border-radius: 14px;

    padding: 23px 14px;

    text-align: center;

    min-height: 115px;

    box-shadow: 0 4px 15px rgba(25, 50, 90, 0.045);
}

.info-icon {
    font-size: 26px;
    margin-bottom: 9px;
}

.info-text {

    color: #344966 !important;

    font-size: 13px;
    font-weight: 700;
}


/* SUBMIT BUTTON */

.stFormSubmitButton button {

    background: #1769d2 !important;

    color: #ffffff !important;

    border: none !important;
    border-radius: 10px !important;

    min-height: 49px;

    font-size: 15px;
    font-weight: 750;
}

.stFormSubmitButton button:hover {

    background: #1054ad !important;

    color: #ffffff !important;
}


/* RESULT CARDS */

.result-card {

    background: #ffffff;

    border: 1px solid #dce5f1;
    border-radius: 15px;

    padding: 27px;

    min-height: 145px;

    box-shadow: 0 4px 15px rgba(25, 50, 90, 0.045);
}

.result-heading {

    color: #40536f !important;

    font-size: 12px;
    font-weight: 750;

    letter-spacing: 0.7px;
}

.result-number {

    color: #1769d2 !important;

    font-size: 34px;
    font-weight: 800;

    margin-top: 18px;
}

.pass-result {

    color: #087a49 !important;

    font-size: 32px;
    font-weight: 800;

    margin-top: 18px;
}

.fail-result {

    color: #c62828 !important;

    font-size: 32px;
    font-weight: 800;

    margin-top: 18px;
}


/* FOOTER */

.footer {

    background: #ffffff !important;

    border: 1px solid #dce5f1;
    border-radius: 13px;

    text-align: center;

    padding: 22px;

    margin-top: 25px;

    color: #40536f !important;

    font-size: 13px;
    line-height: 1.9;
}

.footer strong {

    color: #173f70 !important;

    font-size: 14px;
}


/* RESPONSIVE */

@media (max-width: 768px) {

    .block-container {
        padding: 1rem;
    }

    .header-box {
        padding: 23px;
    }

    .header-box h1 {
        font-size: 25px;
    }

    .result-card {
        padding: 18px;
    }

}

</style>
""", unsafe_allow_html=True)


# =========================================================
# 3. LOAD MODELS AND DATASET
# =========================================================

@st.cache_resource
def load_models():

    regression_model = joblib.load("regression_model.pkl")
    classification_model = joblib.load("classification_model.pkl")
    feature_columns = joblib.load("feature_columns.pkl")

    return regression_model, classification_model, feature_columns


@st.cache_data
def load_dataset():

    return pd.read_csv("student-mat.csv", sep=";")


try:

    reg_model, class_model, feature_columns = load_models()
    data = load_dataset()

except Exception as error:

    st.error(f"Unable to load application files: {error}")
    st.stop()


# =========================================================
# 4. SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown("""
    <div class="sidebar-brand">
        <div class="sidebar-brand-title">🎓 EduMetric</div>
        <div class="sidebar-brand-subtitle">
            STUDENT PERFORMANCE ANALYTICS
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="sidebar-heading">MAIN MENU</div>

    <div class="sidebar-nav sidebar-nav-active">
        <span>▦</span> Dashboard
    </div>

    <div class="sidebar-nav">
        <span>👤</span> Student Information
    </div>

    <div class="sidebar-nav">
        <span>📊</span> Performance Prediction
    </div>

    <div class="sidebar-nav">
        <span>🎯</span> Prediction Results
    </div>

    <div class="sidebar-heading">APPLICATION DETAILS</div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="sidebar-info">
        <div class="sidebar-info-title">📚 Dataset Overview</div>
        <div class="sidebar-info-text">
            Subject: Mathematics<br>
            Total Records: {len(data)}<br>
            Input Variables: {len(feature_columns)}
        </div>
    </div>

    <div class="sidebar-info">
        <div class="sidebar-info-title">🤖 Prediction Models</div>
        <div class="sidebar-info-text">
            Linear Regression<br>
            Random Forest Classifier
        </div>
    </div>

    <div class="sidebar-heading">TECHNOLOGY</div>

    <div class="sidebar-nav">🐍 Python</div>
    <div class="sidebar-nav">📊 Pandas</div>
    <div class="sidebar-nav">🤖 Scikit-learn</div>
    <div class="sidebar-nav">🌐 Streamlit</div>

    <div class="sidebar-footer">
        EduMetric<br>
        Student Performance Analytics<br>
        Version 1.0
    </div>
    """, unsafe_allow_html=True)


# =========================================================
# 5. MAIN HEADER
# =========================================================

st.markdown("""
<div class="header-box">
    <h1>Student Performance Prediction</h1>
    <p>
        Enter student details and get an instant estimate
        of academic performance.
    </p>
</div>
""", unsafe_allow_html=True)


# =========================================================
# 6. OVERVIEW CARDS
# =========================================================

card1, card2 = st.columns(2)

with card1:

    st.markdown("""
    <div class="info-card">
        <div class="info-icon">📊</div>
        <div class="info-text">Final Marks Prediction</div>
    </div>
    """, unsafe_allow_html=True)

with card2:

    st.markdown("""
    <div class="info-card">
        <div class="info-icon">🎯</div>
        <div class="info-text">Pass / Fail Classification</div>
    </div>
    """, unsafe_allow_html=True)


# =========================================================
# 7. FORM SECTIONS
# =========================================================

sections = {

    "Student and Family Information": {
        "icon": "👤",
        "description": "Personal and family background details.",
        "columns": [
            "school", "sex", "age", "address",
            "famsize", "Pstatus", "Medu", "Fedu",
            "Mjob", "Fjob", "reason", "guardian"
        ]
    },

    "Study Information": {
        "icon": "📚",
        "description": "Educational and study-related details.",
        "columns": [
            "traveltime", "studytime", "failures",
            "schoolsup", "famsup", "paid",
            "activities", "nursery", "higher",
            "internet", "romantic"
        ]
    },

    "Lifestyle and Health Information": {
        "icon": "❤️",
        "description": "Lifestyle, family relationships and health.",
        "columns": [
            "famrel", "freetime", "goout",
            "Dalc", "Walc", "health", "absences"
        ]
    },

    "Previous Examination Marks": {
        "icon": "📝",
        "description": "Previous academic examination grades.",
        "columns": ["G1", "G2"]
    }

}


# =========================================================
# 8. FIELD LABELS
# =========================================================

labels = {

    "Pstatus": "Parents' Living Status",
    "Medu": "Mother's Education",
    "Fedu": "Father's Education",
    "Mjob": "Mother's Occupation",
    "Fjob": "Father's Occupation",
    "famrel": "Family Relationship Quality",
    "Dalc": "Workday Alcohol Consumption",
    "Walc": "Weekend Alcohol Consumption",
    "G1": "First Period Grade",
    "G2": "Second Period Grade",
    "famsize": "Family Size",
    "traveltime": "Travel Time to School",
    "studytime": "Weekly Study Time",
    "failures": "Previous Class Failures",
    "schoolsup": "School Educational Support",
    "famsup": "Family Educational Support",
    "activities": "Extracurricular Activities",
    "nursery": "Nursery School Attendance",
    "higher": "Higher Education Interest",
    "freetime": "Free Time",
    "goout": "Going Out with Friends",
    "health": "Current Health Status",
    "absences": "School Absences",
    "romantic": "Romantic Relationship"

}


# =========================================================
# 9. STUDENT INPUT FORM
# =========================================================

st.markdown("""
<div class="page-heading">Student Information</div>

<div class="page-description">
Enter the required information to generate an academic performance prediction.
</div>
""", unsafe_allow_html=True)


input_data = {}


with st.form("student_prediction_form"):

    for section_name, section_info in sections.items():

        with st.container(border=True):

            st.markdown(
                f'<div class="section-heading">'
                f'{section_info["icon"]} {section_name}'
                f'</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                f'<div class="section-description">'
                f'{section_info["description"]}'
                f'</div>',
                unsafe_allow_html=True
            )

            left, right = st.columns(2)

            for index, column in enumerate(section_info["columns"]):

                current_column = left if index % 2 == 0 else right

                with current_column:

                    field_label = labels.get(
                        column,
                        column.replace("_", " ").title()
                    )

                    # CATEGORICAL INPUTS

                    if data[column].dtype == "object":

                        options = sorted(
                            data[column].dropna().unique().tolist()
                        )

                        input_data[column] = st.selectbox(
                            field_label,
                            ["Select an option"] + options,
                            index=0,
                            key=f"field_{column}"
                        )

                    # NUMERICAL INPUTS

                    else:

                        minimum = int(data[column].min())
                        maximum = int(data[column].max())

                        input_data[column] = st.number_input(
                            field_label,
                            min_value=minimum,
                            max_value=maximum,
                            value=minimum,
                            step=1,
                            help=f"Allowed range: {minimum} to {maximum}",
                            key=f"field_{column}"
                        )

                        st.caption(
                            f"Allowed range: {minimum} – {maximum}"
                        )

    st.write("")

    submit = st.form_submit_button(
        "Generate Performance Prediction",
        use_container_width=True
    )


# =========================================================
# 10. INPUT VALIDATION
# =========================================================

if submit:

    missing_fields = [
        column
        for column, value in input_data.items()
        if value is None or value == "Select an option"
    ]

    if missing_fields:

        st.warning(
            "Please complete all required fields before continuing."
        )

        st.write("Missing information:")

        for column in missing_fields:
            st.write(f"• {labels.get(column, column)}")

    else:

        # ================================================
        # 11. PREPARE STUDENT DATA
        # ================================================

        student = pd.DataFrame([input_data])

        categorical_columns = data.drop(
            columns=["G3"]
        ).select_dtypes(
            include="object"
        ).columns

        for column in categorical_columns:

            categories = sorted(
                data[column].dropna().unique().tolist()
            )

            student[column] = pd.Categorical(
                student[column],
                categories=categories
            )

        student = pd.get_dummies(
            student,
            drop_first=True,
            dtype=int
        )

        student = student.reindex(
            columns=feature_columns,
            fill_value=0
        )


        # ================================================
        # 12. PREDICTION
        # ================================================

        try:

            marks = reg_model.predict(student)[0]
            result = class_model.predict(student)[0]

        except Exception as error:

            st.error(f"Prediction error: {error}")
            st.stop()


        # ================================================
        # 13. DISPLAY RESULTS
        # ================================================

        st.divider()

        st.markdown("""
        <div class="page-heading">Prediction Results</div>

        <div class="page-description">
        Estimated academic performance based on the submitted information.
        </div>
        """, unsafe_allow_html=True)

        result_col1, result_col2 = st.columns(2)

        with result_col1:

            st.markdown(f"""
            <div class="result-card">
                <div class="result-heading">
                    PREDICTED FINAL MARKS
                </div>
                <div class="result-number">
                    {marks:.2f} / 20
                </div>
            </div>
            """, unsafe_allow_html=True)

        with result_col2:

            if result == 1:

                st.markdown("""
                <div class="result-card">
                    <div class="result-heading">
                        PREDICTED STUDENT RESULT
                    </div>
                    <div class="pass-result">
                        ✓ PASS
                    </div>
                </div>
                """, unsafe_allow_html=True)

            else:

                st.markdown("""
                <div class="result-card">
                    <div class="result-heading">
                        PREDICTED STUDENT RESULT
                    </div>
                    <div class="fail-result">
                        ✕ FAIL
                    </div>
                </div>
                """, unsafe_allow_html=True)

        st.write("")

        st.info(
            "Predictions are estimates generated by the trained "
            "machine learning models."
        )


# =========================================================
# 14. FOOTER
# =========================================================

st.divider()

st.markdown("""
<div class="footer">
    <strong>🎓 EduMetric | Student Performance Analytics</strong>
    <br>
    Enter student details and receive an academic performance estimate.
    <br>
    © 2026 EduMetric
</div>
""", unsafe_allow_html=True)
