
import streamlit as st
import pandas as pd
import joblib

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Student Performance Predictor",
    page_icon="🎓",
    layout="wide"
)

# ==========================================
# 2. CUSTOM CSS DESIGN
# ==========================================

st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #f4f7fc;
}

/* Main content */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Main heading */
.main-title {
    color: #123b70;
    font-size: 34px;
    font-weight: 800;
    margin-bottom: 5px;
}

.subtitle {
    color: #64748b;
    font-size: 16px;
    margin-bottom: 25px;
}

/* Section headings */
.section-title {
    color: #174a85;
    font-size: 21px;
    font-weight: 700;
    padding-bottom: 8px;
    border-bottom: 2px solid #dbeafe;
    margin-top: 15px;
}

/* Input labels */
label {
    color: #1e3a5f !important;
    font-weight: 600 !important;
}

/* Buttons */
.stButton > button,
.stFormSubmitButton > button {
    background-color: #1769d2;
    color: white;
    border: none;
    border-radius: 9px;
    padding: 12px;
    font-weight: 700;
    min-height: 45px;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background-color: #0e4fa8;
    color: white;
}

/* Prediction cards */
.result-card {
    background: white;
    border: 1px solid #dbeafe;
    border-radius: 15px;
    padding: 24px;
    text-align: center;
    box-shadow: 0 4px 15px rgba(30, 64, 120, 0.07);
    min-height: 145px;
}

.result-label {
    color: #64748b;
    font-size: 15px;
    font-weight: 600;
}

.result-value {
    color: #1769d2;
    font-size: 30px;
    font-weight: 800;
    margin-top: 12px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #eaf2ff;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# 3. LOAD SAVED FILES
# ==========================================

@st.cache_resource
def load_models():
    regression = joblib.load("regression_model.pkl")
    classification = joblib.load("classification_model.pkl")
    features = joblib.load("feature_columns.pkl")
    return regression, classification, features

@st.cache_data
def load_dataset():
    return pd.read_csv("student-mat.csv", sep=";")

reg_model, class_model, feature_columns = load_models()
data = load_dataset()

# ==========================================
# 4. SIDEBAR
# ==========================================

with st.sidebar:

    st.title("🎓 Student Predictor")

    st.write("Machine Learning Based Prediction System")

    st.divider()

    st.subheader("About Project")

    st.write(
        "This application predicts student final marks "
        "and Pass/Fail results using machine learning."
    )

    st.divider()

    st.subheader("Prediction Models")

    st.write("📊 Linear Regression")
    st.write("🎯 Random Forest Classifier")

    st.divider()

    st.caption("Student Performance Prediction System")

# ==========================================
# 5. MAIN HEADER
# ==========================================

st.markdown(
    '<div class="main-title">Student Performance Prediction</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Enter student information to predict academic performance.</div>',
    unsafe_allow_html=True
)

st.info(
    "Complete all fields. Numerical fields show their valid ranges."
)

# ==========================================
# 6. FIELD GROUPS
# ==========================================

sections = {
    "👤 Student and Family Details": [
        "school", "sex", "age", "address",
        "famsize", "Pstatus", "Medu", "Fedu",
        "Mjob", "Fjob", "reason", "guardian"
    ],

    "📚 Study Related Details": [
        "traveltime", "studytime", "failures",
        "schoolsup", "famsup", "paid",
        "activities", "nursery", "higher",
        "internet", "romantic"
    ],

    "❤️ Lifestyle and Health Details": [
        "famrel", "freetime", "goout",
        "Dalc", "Walc", "health", "absences"
    ],

    "📝 Previous Examination Marks": [
        "G1", "G2"
    ]
}

# Human-readable labels
labels = {
    "Pstatus": "Parents' Living Status",
    "Medu": "Mother's Education",
    "Fedu": "Father's Education",
    "Mjob": "Mother's Job",
    "Fjob": "Father's Job",
    "famrel": "Family Relationship Quality",
    "Dalc": "Workday Alcohol Consumption",
    "Walc": "Weekend Alcohol Consumption",
    "G1": "First Period Grade",
    "G2": "Second Period Grade"
}

# ==========================================
# 7. STUDENT INPUT FORM
# ==========================================

input_data = {}

with st.form("student_form"):

    for section, columns in sections.items():

        st.markdown(
            f'<div class="section-title">{section}</div>',
            unsafe_allow_html=True
        )

        left, right = st.columns(2)

        for index, column in enumerate(columns):

            current_column = left if index % 2 == 0 else right

            with current_column:

                label = labels.get(column, column.replace("_", " ").title())

                # Categorical input
                if data[column].dtype == "object":

                    options = sorted(
                        data[column].dropna().unique().tolist()
                    )

                    input_data[column] = st.selectbox(
                        label,
                        ["Select an option"] + options,
                        index=0,
                        key=f"input_{column}"
                    )

                # Numerical input
                else:

                    minimum = int(data[column].min())
                    maximum = int(data[column].max())

                    input_data[column] = st.number_input(
                        label,
                        min_value=minimum,
                        max_value=maximum,
                        value=None,
                        placeholder=f"Enter {label}",
                        step=1,
                        help=f"Valid range: {minimum} to {maximum}",
                        key=f"input_{column}"
                    )

                    st.caption(
                        f"Valid range: {minimum} – {maximum}"
                    )

    st.divider()

    submit = st.form_submit_button(
        "🔍 Predict Student Performance",
        use_container_width=True
    )

# ==========================================
# 8. PREDICTION
# ==========================================

if submit:

    empty_fields = [
        column
        for column, value in input_data.items()
        if value is None or value == "Select an option"
    ]

    if empty_fields:

        st.warning("Please complete all fields before prediction.")

        st.write("Missing fields:")

        for field in empty_fields:
            st.write(f"• {labels.get(field, field)}")

    else:

        # Convert input into DataFrame
        student = pd.DataFrame([input_data])

        # Use the same category order as training
        categorical_columns = data.drop(
            columns=["G3"]
        ).select_dtypes(include="object").columns

        for column in categorical_columns:

            categories = sorted(
                data[column].dropna().unique().tolist()
            )

            student[column] = pd.Categorical(
                student[column],
                categories=categories
            )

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

        # Make predictions
        marks = reg_model.predict(student)[0]
        result = class_model.predict(student)[0]

        # ==================================
        # 9. DISPLAY PREDICTION RESULTS
        # ==================================

        st.divider()

        st.markdown(
            '<div class="section-title">📊 Prediction Results</div>',
            unsafe_allow_html=True
        )

        col1, col2 = st.columns(2)

        with col1:

            st.markdown(f"""
            <div class="result-card">
                <div class="result-label">Predicted Final Marks</div>
                <div class="result-value">{marks:.2f} / 20</div>
            </div>
            """, unsafe_allow_html=True)

        with col2:

            result_text = "PASS" if result == 1 else "FAIL"
            result_color = "#16a34a" if result == 1 else "#dc2626"

            st.markdown(f"""
            <div class="result-card">
                <div class="result-label">Predicted Student Result</div>
                <div style="color:{result_color};
                            font-size:30px;
                            font-weight:800;
                            margin-top:12px;">
                    {result_text}
                </div>
            </div>
            """, unsafe_allow_html=True)

        st.caption(
            "Note: Predictions are estimates based on the trained machine learning models."
        )

# ==========================================
# 10. FOOTER
# ==========================================

st.divider()

st.caption(
    "Student Performance Prediction System | Machine Learning Project"
)
