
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
# 2. PROFESSIONAL WEBSITE CSS
# =========================================================

st.markdown("""
<style>

/* ---------- GLOBAL ---------- */

.stApp {
    background: #f4f7fc;
    color: #172b4d;
}

.block-container {
    max-width: 1380px;
    padding: 2rem 2.5rem 2rem 2.5rem;
}

/* Hide Streamlit top header */
[data-testid="stHeader"] {
    background: transparent !important;
    display: none !important;
}

[data-testid="stToolbar"],
[data-testid="stDecoration"],
#MainMenu {
    display: none !important;
}


/* ---------- SIDEBAR ---------- */

[data-testid="stSidebar"] {
    background: #ffffff !important;
    border-right: 1px solid #e5eaf2 !important;
}

[data-testid="stSidebar"] > div:first-child {
    padding: 1.5rem 1rem;
}

/* Sidebar text */
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #263b59 !important;
}

/* Brand panel */
.sidebar-brand {
    background: linear-gradient(135deg, #123b70, #2878d0);
    border-radius: 15px;
    padding: 20px 16px;
    margin-bottom: 26px;
}

.sidebar-brand-title {
    color: #ffffff !important;
    font-size: 23px;
    font-weight: 800;
    letter-spacing: -0.5px;
}

.sidebar-brand-subtitle {
    color: #dceaff !important;
    font-size: 12px;
    margin-top: 7px;
}

/* Sidebar section headings */
.sidebar-heading {
    color: #8a99ad !important;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1.4px;
    text-transform: uppercase;
    margin-top: 22px;
    margin-bottom: 10px;
}

/* Sidebar navigation items */
.sidebar-nav {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 11px 13px;
    margin: 5px 0;
    border-radius: 9px;
    color: #40536f !important;
    font-size: 13px;
    font-weight: 600;
}

.sidebar-nav-active {
    background: #eaf2ff;
    color: #1769d2 !important;
    border-left: 3px solid #1769d2;
}

.sidebar-nav-icon {
    font-size: 17px;
}

/* Sidebar information panel */
.sidebar-info {
    background: #f5f8fd;
    border: 1px solid #e5edf7;
    padding: 14px;
    border-radius: 11px;
    margin-top: 10px;
}

.sidebar-info-title {
    color: #173f70 !important;
    font-size: 12px;
    font-weight: 750;
    margin-bottom: 8px;
}

.sidebar-info-text {
    color: #64748b !important;
    font-size: 12px;
    line-height: 1.8;
}

/* Sidebar footer */
.sidebar-footer {
    border-top: 1px solid #e5eaf2;
    margin-top: 30px;
    padding-top: 17px;
    color: #8492a6 !important;
    font-size: 11px;
    line-height: 1.8;
}


/* ---------- MAIN HEADER ---------- */

.header-box {
    background: linear-gradient(120deg, #123b70, #2878d0);
    padding: 35px;
    border-radius: 18px;
    margin-bottom: 26px;
    box-shadow: 0 8px 25px rgba(25, 77, 140, 0.13);
}

.header-box h1 {
    color: #ffffff !important;
    font-size: 34px;
    font-weight: 800;
    margin: 0 0 12px 0;
}

.header-box p {
    color: #e5efff !important;
    font-size: 15px;
    margin: 0;
    line-height: 1.7;
}


/* ---------- PAGE HEADINGS ---------- */

.page-heading {
    color: #173f70 !important;
    font-size: 25px;
    font-weight: 800;
    margin-top: 28px;
    margin-bottom: 6px;
}

.page-description {
    color: #75849a !important;
    font-size: 13px;
    margin-bottom: 22px;
}

.section-heading {
    color: #173f70 !important;
    font-size: 19px;
    font-weight: 750;
}

.section-description {
    color: #78869b !important;
    font-size: 13px;
    margin-bottom: 18px;
}


/* ---------- ALL CONTAINERS ---------- */

[data-testid="stVerticalBlockBorderWrapper"] {
    background: #ffffff !important;
    border: 1px solid #e3eaf3 !important;
    border-radius: 14px !important;
    padding: 14px !important;
    box-shadow: 0 3px 12px rgba(25, 50, 90, 0.035);
}


/* ---------- DROPDOWN LABELS ---------- */

.stSelectbox label,
.stNumberInput label {
    color: #243b5a !important;
    font-size: 13px !important;
    font-weight: 650 !important;
}

/* Selected dropdown field */
.stSelectbox div[data-baseweb="select"] > div {
    background: #ffffff !important;
    border: 1px solid #d5deea !important;
    border-radius: 9px !important;
    min-height: 43px;
}

/* Selected dropdown text */
.stSelectbox div[data-baseweb="select"] *,
.stSelectbox div[data-baseweb="select"] input {
    color: #111827 !important;
    -webkit-text-fill-color: #111827 !important;
}

/* Dropdown options menu */
[data-baseweb="popover"],
[data-baseweb="menu"],
ul[role="listbox"] {
    background: #ffffff !important;
}

/* Individual dropdown options */
[role="option"] {
    background: #ffffff !important;
    color: #111827 !important;
    font-size: 14px !important;
}

/* Dropdown option hover */
[role="option"]:hover {
    background: #eaf2ff !important;
    color: #123b70 !important;
}

/* Selected dropdown option */
[aria-selected="true"] {
    background: #eaf2ff !important;
    color: #123b70 !important;
}

/* Dropdown arrow */
.stSelectbox svg {
    fill: #263b59 !important;
    color: #263b59 !important;
}


/* ---------- NUMBER INPUTS ---------- */

.stNumberInput input {
    background: #ffffff !important;
    color: #111827 !important;
    -webkit-text-fill-color: #111827 !important;
    border: 1px solid #d5deea !important;
    border-radius: 9px !important;
    min-height: 43px;
}

/* Number input buttons */
.stNumberInput button {
    background: #f1f5fb !important;
    color: #263b59 !important;
    border-color: #d5deea !important;
}

/* Help and valid range text */
.stCaption,
[data-testid="stCaptionContainer"] {
    color: #7b8798 !important;
    font-size: 11px !important;
}


/* ---------- OVERVIEW CARDS ---------- */

.info-card {
    background: #ffffff;
    border: 1px solid #e3eaf3;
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
    color: #40536f !important;
    font-size: 13px;
    font-weight: 650;
}


/* ---------- BUTTON ---------- */

.stFormSubmitButton button {
    background: #1769d2 !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 10px !important;
    min-height: 49px;
    font-size: 15px;
    font-weight: 750;
    transition: 0.2s;
}

.stFormSubmitButton button:hover {
    background: #1054ad !important;
    box-shadow: 0 5px 13px rgba(23, 105, 210, 0.2);
}


/* ---------- RESULTS ---------- */

.result-card {
    background: #ffffff;
    border: 1px solid #e3eaf3;
    border-radius: 15px;
    padding: 27px;
    min-height: 145px;
    box-shadow: 0 4px 15px rgba(25, 50, 90, 0.045);
}

.result-heading {
    color: #718096 !important;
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
    color: #15945b !important;
    font-size: 32px;
    font-weight: 800;
    margin-top: 18px;
}

.fail-result {
    color: #dc4545 !important;
    font-size: 32px;
    font-weight: 800;
    margin-top: 18px;
}


/* ---------- FOOTER ---------- */

.footer {
    background: #ffffff !important;
    border: 1px solid #e3eaf3;
    border-radius: 13px;
    text-align: center;
    padding: 22px;
    margin-top: 25px;
    color: #53657e !important;
    font-size: 12px;
    line-height: 1.8;
}

.footer strong {
    color: #173f70 !important;
    font-size: 14px;
}


/* ---------- RESPONSIVE ---------- */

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
# 4. PROFESSIONAL SIDEBAR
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

    st.markdown(
        '<div class="sidebar-heading">MAIN MENU</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="sidebar-nav sidebar-nav-active">
        <span class="sidebar-nav-icon">▦</span>
        Dashboard
    </div>
    <div class="sidebar-nav">
        <span class="sidebar-nav-icon">👤</span>
        Student Information
    </div>
    <div class="sidebar-nav">
        <span class="sidebar-nav-icon">📊</span>
        Performance Prediction
    </div>
    <div class="sidebar-nav">
        <span class="sidebar-nav-icon">🎯</span>
        Prediction Results
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="sidebar-heading">APPLICATION DETAILS</div>',
        unsafe_allow_html=True
    )

    st.markdown(f"""
    <div class="sidebar-info">
        <div class="sidebar-info-title">📚 Dataset Overview</div>
        <div class="sidebar-info-text">
            Subject: Mathematics<br>
            Total Records: {len(data)}<br>
            Input Variables: {len(feature_columns)}
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="sidebar-info">
        <div class="sidebar-info-title">🤖 Prediction Engines</div>
        <div class="sidebar-info-text">
            Linear Regression<br>
            Random Forest Classifier
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="sidebar-heading">TECHNOLOGY</div>

    <div class="sidebar-nav">
        <span class="sidebar-nav-icon">🐍</span>
        Python
    </div>
    <div class="sidebar-nav">
        <span class="sidebar-nav-icon">📊</span>
        Pandas
    </div>
    <div class="sidebar-nav">
        <span class="sidebar-nav-icon">🤖</span>
        Scikit-learn
    </div>
    <div class="sidebar-nav">
        <span class="sidebar-nav-icon">🌐</span>
        Streamlit
    </div>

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
        Analyze academic indicators and estimate student
        examination performance using machine learning.
    </p>
</div>
""", unsafe_allow_html=True)


# =========================================================
# 6. OVERVIEW CARDS
# =========================================================

card1, card2, card3 = st.columns(3)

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

with card3:

    st.markdown("""
    <div class="info-card">
        <div class="info-icon">🤖</div>
        <div class="info-text">Machine Learning Analysis</div>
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

                    # CATEGORICAL FIELDS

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

                    # NUMERICAL FIELDS

                    else:

                        minimum = int(data[column].min())
                        maximum = int(data[column].max())

                        input_data[column] = st.number_input(
                            field_label,
                            min_value=minimum,
                            max_value=maximum,
                            value=None,
                            placeholder=f"Enter {field_label}",
                            step=1,
                            help=f"Valid range: {minimum} to {maximum}",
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

        # Match category order with training dataset

        for column in categorical_columns:

            categories = sorted(
                data[column].dropna().unique().tolist()
            )

            student[column] = pd.Categorical(
                student[column],
                categories=categories
            )

        # Convert categorical values into numerical columns

        student = pd.get_dummies(
            student,
            drop_first=True,
            dtype=int
        )

        # Match saved model feature columns

        student = student.reindex(
            columns=feature_columns,
            fill_value=0
        )


        # ================================================
        # 12. PREDICTION
        # ================================================

        marks = reg_model.predict(student)[0]
        result = class_model.predict(student)[0]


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
# 14. PROFESSIONAL FOOTER
# =========================================================

st.divider()

st.markdown("""
<div class="footer">
    <strong>🎓 EduMetric | Student Performance Analytics</strong>
    <br>
    Intelligent academic performance estimation powered by machine learning.
    <br>
    <span style="color:#8794a8;">
        © 2026 EduMetric. All rights reserved.
    </span>
</div>
""", unsafe_allow_html=True)
