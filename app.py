
import streamlit as st
import pandas as pd
import joblib


# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Academic Insights | Student Performance",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# 2. CUSTOM CSS DESIGN
# =====================================================

st.markdown("""
<style>

/* =================================
   MAIN PAGE
================================= */

.stApp {
    background-color: #f5f7fb !important;
}

.block-container {
    max-width: 1300px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Hide Streamlit application header */
[data-testid="stHeader"] {
    display: none !important;
}

[data-testid="stToolbar"] {
    display: none !important;
}

[data-testid="stDecoration"] {
    display: none !important;
}

#MainMenu {
    display: none !important;
}


/* =================================
   SIDEBAR
================================= */

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #10243e 0%, #0b1a2e 100%) !important;
    border-right: 1px solid #20354f;
}

[data-testid="stSidebar"] [data-testid="stSidebarContent"] {
    padding: 1.5rem 1.15rem;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] label {
    color: #e7eef8 !important;
}

[data-testid="stSidebar"] hr {
    border-color: #2a3e57 !important;
}

[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {
    color: #91a4bc !important;
}

.sidebar-brand {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 4px 0 24px;
}

.sidebar-brand-mark {
    display: grid;
    place-items: center;
    width: 42px;
    height: 42px;
    flex: 0 0 42px;
    border-radius: 13px;
    background: linear-gradient(145deg, #4a9cff, #2168d5);
    color: #ffffff !important;
    font-size: 19px;
    font-weight: 800;
    box-shadow: 0 7px 18px rgba(34, 111, 220, 0.3);
}

.sidebar-brand-title {
    color: #ffffff;
    font-size: 15px;
    font-weight: 750;
    letter-spacing: 0.01em;
}

.sidebar-brand-caption {
    color: #91a4bc;
    font-size: 11px;
    margin-top: 3px;
}

.sidebar-section-label {
    color: #8297b0;
    font-size: 10px;
    font-weight: 750;
    letter-spacing: 0.13em;
    margin: 8px 0 10px;
}

.sidebar-nav-item {
    display: flex;
    align-items: center;
    gap: 10px;
    border: 1px solid rgba(112, 166, 235, 0.24);
    border-radius: 10px;
    background: rgba(57, 123, 207, 0.18);
    color: #ffffff;
    font-size: 13px;
    font-weight: 650;
    padding: 11px 12px;
    margin-bottom: 22px;
}

.sidebar-nav-icon {
    color: #78b3ff;
    font-size: 16px;
}

.sidebar-model-card,
.sidebar-stat-card {
    border: 1px solid #273c56;
    border-radius: 11px;
    background: rgba(255, 255, 255, 0.045);
    padding: 12px;
    margin-bottom: 9px;
}

.sidebar-card-label {
    color: #91a4bc;
    font-size: 10px;
    font-weight: 650;
    letter-spacing: 0.06em;
    text-transform: uppercase;
}

.sidebar-card-value {
    color: #f4f7fb;
    font-size: 13px;
    font-weight: 650;
    margin-top: 5px;
}

.sidebar-stat-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 8px;
}

.sidebar-stat-card {
    margin: 0;
}

.sidebar-stat-card .sidebar-card-value {
    color: #8fc1ff;
    font-size: 21px;
    font-weight: 750;
    line-height: 1.2;
}

.sidebar-footer {
    border-top: 1px solid #273c56;
    color: #8297b0;
    font-size: 11px;
    line-height: 1.6;
    margin-top: 24px;
    padding-top: 16px;
}


/* =================================
   MAIN HEADER
================================= */

.header-box {
    background: linear-gradient(
        115deg,
        #102844,
        #1757a6
    );
    padding: 36px 40px;
    border-radius: 18px;
    margin-bottom: 27px;
    box-shadow: 0 12px 30px rgba(16, 40, 68, 0.12);
}

.header-box h1 {
    color: #ffffff !important;
    font-size: 32px;
    font-weight: 800;
    margin: 0 0 12px 0;
}

.header-box p {
    color: #e6f0ff !important;
    font-size: 16px;
    margin: 0;
}


/* =================================
   PAGE HEADINGS
================================= */

.page-heading {
    color: #173f70 !important;
    font-size: 27px;
    font-weight: 750;
    margin-top: 25px;
    margin-bottom: 5px;
}

.page-description {
    color: #64748b !important;
    font-size: 14px;
    margin-bottom: 20px;
}

.section-heading {
    color: #174477 !important;
    font-size: 21px;
    font-weight: 750;
    margin-bottom: 5px;
}

.section-description {
    color: #64748b !important;
    font-size: 13px;
    margin-bottom: 20px;
}


/* =================================
   ALL BOXES WHITE
================================= */

[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #ffffff !important;
    border: 1px solid #dce7f5 !important;
    border-radius: 14px !important;
    padding: 15px !important;
}

/* Information cards */
.info-card {
    background-color: #ffffff !important;
    border: 1px solid #dce7f5;
    border-radius: 14px;
    padding: 22px 12px;
    text-align: center;
    min-height: 120px;
    box-shadow: 0 3px 12px rgba(30, 65, 110, 0.05);
}

.info-icon {
    font-size: 27px;
    margin-bottom: 10px;
}

.info-text {
    color: #425570 !important;
    font-size: 14px;
    font-weight: 600;
}


/* =================================
   INPUT FIELDS
================================= */

.stSelectbox label,
.stNumberInput label {
    color: #243b5a !important;
    font-weight: 600 !important;
}

.stSelectbox div[data-baseweb="select"] > div {
    background-color: #ffffff !important;
    color: #111827 !important;
    border-radius: 8px !important;
}

[data-testid="stSelectbox"] [data-baseweb="select"] input,
[data-testid="stSelectbox"] [data-baseweb="select"] div,
[data-testid="stSelectbox"] [data-baseweb="select"] span {
    color: #111827 !important;
}

[data-baseweb="popover"] [data-baseweb="menu"],
[role="listbox"] {
    background-color: #ffffff !important;
    color: #111827 !important;
}

[role="option"] {
    background-color: #ffffff !important;
    color: #111827 !important;
}

[role="option"]:hover,
[role="option"][aria-selected="true"] {
    background-color: #edf4ff !important;
    color: #111827 !important;
}

.stNumberInput input {
    background-color: #ffffff !important;
    border-radius: 8px !important;
    color: #111827 !important;
}

/* Valid range text */
.stCaption {
    color: #718096 !important;
}


/* =================================
   SUBMIT BUTTON
================================= */

.stFormSubmitButton button {
    background-color: #1769d2 !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 10px !important;
    min-height: 48px;
    font-size: 16px;
    font-weight: 700;
}

.stFormSubmitButton button:hover {
    background-color: #1054ad !important;
    color: #ffffff !important;
}


/* =================================
   PREDICTION RESULT CARDS
================================= */

.result-card {
    background-color: #ffffff !important;
    border: 1px solid #dce7f5;
    border-radius: 16px;
    padding: 28px;
    min-height: 155px;
    box-shadow: 0 4px 15px rgba(30, 65, 110, 0.06);
}

.result-heading {
    color: #64748b !important;
    font-size: 14px;
    font-weight: 650;
}

.result-number {
    color: #1769d2 !important;
    font-size: 34px;
    font-weight: 800;
    margin-top: 18px;
}

.pass-result {
    color: #15945b !important;
    font-size: 34px;
    font-weight: 800;
    margin-top: 18px;
}

.fail-result {
    color: #dc4545 !important;
    font-size: 34px;
    font-weight: 800;
    margin-top: 18px;
}


/* =================================
   FOOTER
================================= */

.footer {
    display: block !important;
    width: 100%;
    background-color: #ffffff !important;
    color: #425570 !important;
    border: 1px solid #dce7f5;
    border-radius: 12px;
    text-align: center;
    padding: 24px 15px;
    font-size: 14px;
    font-weight: 600;
    margin-top: 25px;
}

.footer p {
    color: #425570 !important;
}


/* =================================
   RESPONSIVE DESIGN
================================= */

@media (max-width: 768px) {

    .header-box {
        padding: 24px;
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


# =====================================================
# 3. LOAD SAVED MODELS AND DATASET
# =====================================================

@st.cache_resource
def load_models():

    regression_model = joblib.load(
        "regression_model.pkl"
    )

    classification_model = joblib.load(
        "classification_model.pkl"
    )

    feature_columns = joblib.load(
        "feature_columns.pkl"
    )

    return (
        regression_model,
        classification_model,
        feature_columns
    )


@st.cache_data
def load_dataset():

    return pd.read_csv(
        "student-mat.csv",
        sep=";"
    )


try:

    reg_model, class_model, feature_columns = load_models()

    data = load_dataset()

except Exception as error:

    st.error(f"Unable to load project files: {error}")

    st.stop()


# =====================================================
# 4. SIDEBAR
# =====================================================

with st.sidebar:

    st.markdown("""
    <div class="sidebar-brand">
        <div class="sidebar-brand-mark">A</div>
        <div>
            <div class="sidebar-brand-title">Academic Insights</div>
            <div class="sidebar-brand-caption">PERFORMANCE ANALYTICS</div>
        </div>
    </div>
    <div class="sidebar-section-label">WORKSPACE</div>
    <div class="sidebar-nav-item">
        <span class="sidebar-nav-icon">◈</span>
        Prediction workspace
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="sidebar-section-label">MODEL OVERVIEW</div>',
                unsafe_allow_html=True)
    st.markdown("""
    <div class="sidebar-model-card">
        <div class="sidebar-card-label">Marks estimation</div>
        <div class="sidebar-card-value">Linear Regression</div>
    </div>
    <div class="sidebar-model-card">
        <div class="sidebar-card-label">Outcome classification</div>
        <div class="sidebar-card-value">Random Forest</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="sidebar-section-label">MATHEMATICS DATASET</div>',
                unsafe_allow_html=True)
    st.markdown(f"""
    <div class="sidebar-stat-grid">
        <div class="sidebar-stat-card">
            <div class="sidebar-card-label">Records</div>
            <div class="sidebar-card-value">{len(data):,}</div>
        </div>
        <div class="sidebar-stat-card">
            <div class="sidebar-card-label">Inputs</div>
            <div class="sidebar-card-value">{len(feature_columns)}</div>
        </div>
    </div>
    <div class="sidebar-footer">
        Decision support for understanding student performance.
    </div>
    """, unsafe_allow_html=True)


# =====================================================
# 5. MAIN HEADER
# =====================================================

st.markdown("""
<div class="header-box">
<h1>Academic Performance Insights</h1>
<p>Explore estimated final marks and outcome indicators using student and study information.</p>
</div>
""", unsafe_allow_html=True)


# =====================================================
# 6. OVERVIEW CARDS
# =====================================================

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
    <div class="info-text">Machine Learning Models</div>
    </div>
    """, unsafe_allow_html=True)


# =====================================================
# 7. INPUT SECTION DEFINITIONS
# =====================================================

sections = {

    "Student and Family Information": {

        "icon": "👤",

        "description": "Enter personal and family background details.",

        "columns": [
            "school", "sex", "age", "address",
            "famsize", "Pstatus", "Medu", "Fedu",
            "Mjob", "Fjob", "reason", "guardian"
        ]

    },

    "Study Information": {

        "icon": "📚",

        "description": "Enter educational and study-related details.",

        "columns": [
            "traveltime", "studytime", "failures",
            "schoolsup", "famsup", "paid",
            "activities", "nursery", "higher",
            "internet", "romantic"
        ]

    },

    "Lifestyle and Health Information": {

        "icon": "❤️",

        "description": "Enter lifestyle, family and health details.",

        "columns": [
            "famrel", "freetime", "goout",
            "Dalc", "Walc", "health", "absences"
        ]

    },

    "Previous Examination Marks": {

        "icon": "📝",

        "description": "Enter previous examination grades.",

        "columns": [
            "G1", "G2"
        ]

    }

}


# =====================================================
# 8. INPUT LABELS
# =====================================================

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


# =====================================================
# 9. STUDENT INFORMATION FORM
# =====================================================

st.markdown("""
<div class="page-heading">Student Information</div>
<div class="page-description">
Complete all four sections to predict student academic performance.
</div>
""", unsafe_allow_html=True)


input_data = {}


with st.form("student_prediction_form"):

    for section_name, section_info in sections.items():

        st.write("")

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

            for index, column in enumerate(
                section_info["columns"]
            ):

                current_column = (
                    left if index % 2 == 0 else right
                )

                with current_column:

                    field_label = labels.get(
                        column,
                        column.replace("_", " ").title()
                    )

                    # CATEGORICAL INPUT

                    if data[column].dtype == "object":

                        options = sorted(
                            data[column]
                            .dropna()
                            .unique()
                            .tolist()
                        )

                        input_data[column] = st.selectbox(
                            field_label,
                            ["Select an option"] + options,
                            index=0,
                            key=f"field_{column}"
                        )

                    # NUMERICAL INPUT

                    else:

                        minimum = int(
                            data[column].min()
                        )

                        maximum = int(
                            data[column].max()
                        )

                        input_data[column] = st.number_input(
                            field_label,
                            min_value=minimum,
                            max_value=maximum,
                            value=None,
                            placeholder=f"Enter {field_label}",
                            step=1,
                            help=(
                                f"Valid range: "
                                f"{minimum} to {maximum}"
                            ),
                            key=f"field_{column}"
                        )

                        st.caption(
                            f"Valid range: {minimum} to {maximum}"
                        )


    st.write("")

    submit = st.form_submit_button(
        "🔍 Predict Student Performance",
        use_container_width=True
    )


# =====================================================
# 10. INPUT VALIDATION
# =====================================================

if submit:

    missing_fields = [

        column

        for column, value in input_data.items()

        if (
            value is None
            or value == "Select an option"
        )

    ]

    if missing_fields:

        st.warning(
            "Please complete all required fields before prediction."
        )

        st.write("Missing Information:")

        for column in missing_fields:

            st.write(
                f"• {labels.get(column, column)}"
            )

    else:

        # =============================================
        # 11. PREPARE INPUT DATA
        # =============================================

        student = pd.DataFrame(
            [input_data]
        )

        categorical_columns = data.drop(
            columns=["G3"]
        ).select_dtypes(
            include="object"
        ).columns

        # Keep category values consistent with training

        for column in categorical_columns:

            categories = sorted(
                data[column]
                .dropna()
                .unique()
                .tolist()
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

        # Match training features

        student = student.reindex(
            columns=feature_columns,
            fill_value=0
        )


        # =============================================
        # 12. MAKE PREDICTIONS
        # =============================================

        marks = reg_model.predict(student)[0]

        result = class_model.predict(student)[0]


        # =============================================
        # 13. DISPLAY PREDICTION RESULTS
        # =============================================

        st.divider()

        st.markdown("""
        <div class="page-heading">
        📊 Prediction Results
        </div>
        <div class="page-description">
        Estimated academic performance based on the submitted details.
        </div>
        """, unsafe_allow_html=True)


        result_col1, result_col2 = st.columns(2)


        # Final marks card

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


        # Pass / Fail card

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
            "Note: Predictions are estimates based on "
            "the trained machine learning models."
        )


# =====================================================
# 14. FOOTER
# =====================================================

st.divider()

st.markdown("""
<div class="footer">
Academic Insights
<br><br>
Performance estimates to support informed academic conversations.
</div>
""", unsafe_allow_html=True)
