
import streamlit as st
import pandas as pd
import joblib

# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Student Performance Predictor",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================================================
# 2. CUSTOM DESIGN
# ==================================================

st.markdown("""
<style>

/* Main background */
.stApp {
    background: #f5f8fd;
}

/* Main content spacing */
.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #eaf2ff;
    border-right: 1px solid #dbe7f7;
}

/* Header */
.header-box {
    background: linear-gradient(120deg, #123d78, #2476d2);
    padding: 30px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}

.header-box h1 {
    color: white;
    font-size: 32px;
    margin-bottom: 8px;
}

.header-box p {
    color: #e4efff;
    font-size: 15px;
    margin-bottom: 0;
}

/* Section heading */
.section-heading {
    color: #174477;
    font-size: 21px;
    font-weight: 750;
    margin-bottom: 5px;
}

.section-description {
    color: #718096;
    font-size: 13px;
    margin-bottom: 20px;
}

/* Input labels */
.stSelectbox label,
.stNumberInput label {
    color: #243b5a !important;
    font-weight: 600 !important;
}

/* Input boxes */
.stSelectbox div[data-baseweb="select"] > div,
.stNumberInput input {
    border-radius: 8px;
}

/* Submit button */
.stFormSubmitButton button {
    background-color: #1769d2;
    color: white;
    border: none;
    border-radius: 10px;
    height: 48px;
    font-size: 16px;
    font-weight: 700;
}

.stFormSubmitButton button:hover {
    background-color: #1054ad;
    color: white;
}

/* Result cards */
.result-card {
    background: white;
    padding: 25px;
    border: 1px solid #dce8f8;
    border-radius: 15px;
    box-shadow: 0 4px 14px rgba(30, 70, 130, 0.06);
    min-height: 150px;
}

.result-heading {
    color: #64748b;
    font-size: 14px;
    font-weight: 600;
}

.result-number {
    color: #1769d2;
    font-size: 32px;
    font-weight: 800;
    margin-top: 15px;
}

.pass-result {
    color: #15945b;
    font-size: 32px;
    font-weight: 800;
    margin-top: 15px;
}

.fail-result {
    color: #dc4545;
    font-size: 32px;
    font-weight: 800;
    margin-top: 15px;
}

/* Small information cards */
.info-card {
    background: white;
    border: 1px solid #e0eaf7;
    border-radius: 12px;
    padding: 16px;
    text-align: center;
}

.info-card h3 {
    color: #1769d2;
    font-size: 23px;
    margin-bottom: 3px;
}

.info-card p {
    color: #718096;
    font-size: 12px;
    margin: 0;
}

/* Footer */
.footer {
    text-align: center;
    color: #8492a6;
    font-size: 12px;
    padding: 20px;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# 3. LOAD MODELS AND DATASET
# ==================================================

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

    st.error(f"Unable to load project files: {error}")
    st.stop()


# ==================================================
# 4. SIDEBAR
# ==================================================

with st.sidebar:

    st.markdown("## 🎓 Student Predictor")

    st.caption("Machine Learning Application")

    st.divider()

    st.markdown("### Project Overview")

    st.write(
        "Predict student academic performance using "
        "student information, study habits and previous grades."
    )

    st.divider()

    st.markdown("### Prediction Algorithms")

    st.write("📊 Linear Regression")
    st.write("🎯 Random Forest Classifier")

    st.divider()

    st.markdown("### Dataset Information")

    st.write("Subject: Mathematics")

    st.write(f"Total records: {len(data)}")

    st.write(f"Input variables: {len(feature_columns)}")

    st.divider()

    st.caption("Student Performance Prediction System")


# ==================================================
# 5. MAIN HEADER
# ==================================================

st.markdown("""
<div class="header-box">

    <h1>🎓 Student Performance Prediction</h1>

    <p>
        A machine learning application to estimate
        student final marks and academic results.
    </p>

</div>
""", unsafe_allow_html=True)


# ==================================================
# 6. PROJECT OVERVIEW
# ==================================================

col1, col2, col3 = st.columns(3)

with col1:

    st.markdown("""
    <div class="info-card">
        <h3>📊</h3>
        <p>Final Marks Prediction</p>
    </div>
    """, unsafe_allow_html=True)

with col2:

    st.markdown("""
    <div class="info-card">
        <h3>🎯</h3>
        <p>Pass / Fail Classification</p>
    </div>
    """, unsafe_allow_html=True)

with col3:

    st.markdown("""
    <div class="info-card">
        <h3>🤖</h3>
        <p>Machine Learning Models</p>
    </div>
    """, unsafe_allow_html=True)


st.write("")


# ==================================================
# 7. INPUT SECTION DEFINITIONS
# ==================================================

sections = {

    "Student & Family Information": {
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
        "description": "Enter the student's educational and study details.",
        "columns": [
            "traveltime", "studytime", "failures",
            "schoolsup", "famsup", "paid",
            "activities", "nursery", "higher",
            "internet", "romantic"
        ]
    },

    "Lifestyle & Health Information": {
        "icon": "❤️",
        "description": "Enter lifestyle, family relationship and health details.",
        "columns": [
            "famrel", "freetime", "goout",
            "Dalc", "Walc", "health", "absences"
        ]
    },

    "Previous Examination Marks": {
        "icon": "📝",
        "description": "Enter the student's previous examination grades.",
        "columns": ["G1", "G2"]
    }

}


# ==================================================
# 8. INPUT LABELS
# ==================================================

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


# ==================================================
# 9. STUDENT INPUT FORM
# ==================================================

st.markdown("## Student Information")

st.caption(
    "Complete all four sections to generate the prediction."
)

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

                    # Categorical fields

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

                    # Numerical fields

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
                            help=(
                                f"Enter a value between "
                                f"{minimum} and {maximum}."
                            ),
                            key=f"field_{column}"
                        )

                        st.caption(
                            f"Valid range: {minimum} to {maximum}"
                        )

    st.write("")

    submit = st.form_submit_button(
        "🔍  Predict Student Performance",
        use_container_width=True
    )


# ==================================================
# 10. VALIDATE INPUT
# ==================================================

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

        st.write("Missing information:")

        for column in missing_fields:

            st.write(
                f"• {labels.get(column, column)}"
            )

    else:

        # ==========================================
        # 11. PREPARE INPUT DATA
        # ==========================================

        student = pd.DataFrame([input_data])

        categorical_columns = data.drop(
            columns=["G3"]
        ).select_dtypes(
            include="object"
        ).columns

        # Maintain the training category order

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

        # Convert categorical values

        student = pd.get_dummies(
            student,
            drop_first=True,
            dtype=int
        )

        # Match model training columns

        student = student.reindex(
            columns=feature_columns,
            fill_value=0
        )

        # ==========================================
        # 12. GENERATE PREDICTIONS
        # ==========================================

        marks = reg_model.predict(student)[0]

        result = class_model.predict(student)[0]

        # ==========================================
        # 13. DISPLAY RESULTS
        # ==========================================

        st.write("")

        st.divider()

        st.markdown("## 📊 Prediction Results")

        st.caption(
            "Your student's predicted academic performance."
        )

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
            "Note: Predictions are estimates based on "
            "the trained machine learning models."
        )


# ==================================================
# 14. FOOTER
# ==================================================

st.write("")

st.divider()

st.markdown("""
<div class="footer">

    Student Performance Prediction System

    <br>

    Developed using Python, Streamlit and Machine Learning

</div>
""", unsafe_allow_html=True)
