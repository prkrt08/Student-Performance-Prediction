import streamlit as st
import pandas as pd
import joblib
import os

# --------------------------------
# 1. Page Configuration
# --------------------------------

st.set_page_config(
    page_title="Student Performance Prediction",
    page_icon="🎓",
    layout="wide"
)

# --------------------------------
# 2. Custom Blue & White CSS Styling
# --------------------------------

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    /* Global Page Background & Typography */
    .stApp {
        background: linear-gradient(180deg, #EAF2FF 0%, #F8FBFF 45%, #FFFFFF 100%);
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
        color: #0F172A;
    }

    /* Hide default Streamlit chrome for a clean website feel */
    #MainMenu { visibility: hidden; }
    footer { visibility: hidden; }
    header[data-testid="stHeader"] { background: transparent; }

    .block-container {
        max-width: 1200px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    /* Top Hero Banner */
    .hero-banner {
        background: linear-gradient(135deg, #0F3D7A 0%, #1D4ED8 55%, #2563EB 100%);
        color: #FFFFFF;
        padding: 2.25rem 2.5rem;
        border-radius: 16px;
        box-shadow: 0 12px 30px rgba(29, 78, 216, 0.22);
        margin-bottom: 1.75rem;
    }

    .hero-banner h1 {
        color: #FFFFFF;
        font-size: 2rem;
        font-weight: 700;
        margin: 0 0 0.5rem 0;
        letter-spacing: -0.02em;
    }

    .hero-banner p {
        color: #DBEAFE;
        font-size: 1.05rem;
        margin: 0;
        line-height: 1.5;
    }

    /* Form Card Container */
    div[data-testid="stForm"] {
        background: rgba(255, 255, 255, 0.94);
        border: 1px solid #BFDBFE;
        border-radius: 16px;
        padding: 2rem 2rem 1.75rem 2rem;
        box-shadow: 0 10px 28px rgba(30, 64, 175, 0.08);
    }

    /* Section Headings */
    h2, h3 {
        color: #1E3A8A !important;
        font-weight: 700 !important;
    }

    /* Widget Labels */
    div[data-testid="stWidgetLabel"] label,
    div[data-testid="stWidgetLabel"] p {
        color: #1E3A8A !important;
        font-weight: 600 !important;
        font-size: 0.9rem !important;
    }

    /* Transparent Select Boxes */
    div[data-baseweb="select"] > div {
        background-color: transparent !important;
        background: transparent !important;
        border: 1.5px solid #93C5FD !important;
        border-radius: 10px !important;
        color: #0F172A !important;
        transition: border-color 0.2s ease, box-shadow 0.2s ease;
    }

    div[data-baseweb="select"] > div:hover {
        border-color: #2563EB !important;
    }

    div[data-baseweb="select"] > div:focus-within {
        background-color: transparent !important;
        border-color: #1D4ED8 !important;
        box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.15) !important;
    }

    div[data-baseweb="select"] span,
    div[data-baseweb="select"] input {
        background-color: transparent !important;
        color: #0F172A !important;
    }

    div[data-baseweb="select"] svg {
        fill: #1D4ED8 !important;
    }

    /* Selectbox Dropdown Menu */
    div[data-baseweb="popover"],
    ul[data-baseweb="menu"] {
        background-color: rgba(255, 255, 255, 0.96) !important;
        backdrop-filter: blur(8px);
        border: 1px solid #BFDBFE !important;
        border-radius: 10px !important;
    }

    ul[data-baseweb="menu"] li {
        color: #0F172A !important;
    }

    ul[data-baseweb="menu"] li:hover {
        background-color: #EFF6FF !important;
        color: #1D4ED8 !important;
    }

    /* Number Input & +/- Stepper Buttons */
    div[data-testid="stNumberInput"] > div {
        background-color: #FFFFFF !important;
        border: 1.5px solid #93C5FD !important;
        border-radius: 10px !important;
        overflow: hidden;
        transition: border-color 0.2s ease, box-shadow 0.2s ease;
    }

    div[data-testid="stNumberInput"] > div:focus-within {
        border-color: #1D4ED8 !important;
        box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.15) !important;
    }

    div[data-testid="stNumberInput"] input {
        background-color: #FFFFFF !important;
        color: #0F172A !important;
        font-weight: 600 !important;
    }

    div[data-testid="stNumberInput"] button {
        background-color: #EFF6FF !important;
        color: #1D4ED8 !important;
        border-left: 1px solid #BFDBFE !important;
        transition: background-color 0.2s ease, color 0.2s ease;
    }

    div[data-testid="stNumberInput"] button:hover {
        background-color: #1D4ED8 !important;
        color: #FFFFFF !important;
    }

    div[data-testid="stNumberInput"] button svg {
        fill: currentColor !important;
    }

    /* Primary Submit Button */
    div[data-testid="stFormSubmitButton"] > button {
        background: linear-gradient(135deg, #1D4ED8 0%, #2563EB 100%) !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 0.75rem 1.5rem !important;
        font-weight: 600 !important;
        font-size: 1rem !important;
        letter-spacing: 0.02em;
        margin-top: 0.75rem;
        box-shadow: 0 6px 18px rgba(37, 99, 235, 0.28) !important;
        transition: transform 0.15s ease, box-shadow 0.2s ease !important;
    }

    div[data-testid="stFormSubmitButton"] > button:hover {
        background: linear-gradient(135deg, #1E40AF 0%, #1D4ED8 100%) !important;
        box-shadow: 0 8px 22px rgba(29, 78, 216, 0.38) !important;
        transform: translateY(-1px);
    }

    /* Prediction Metric Card */
    div[data-testid="stMetric"] {
        background: #FFFFFF;
        border: 1px solid #BFDBFE;
        border-left: 5px solid #2563EB;
        border-radius: 12px;
        padding: 1.25rem 1.5rem;
        box-shadow: 0 6px 18px rgba(30, 64, 175, 0.07);
    }

    div[data-testid="stMetricLabel"] p {
        color: #1E3A8A !important;
        font-weight: 600 !important;
    }

    div[data-testid="stMetricValue"] {
        color: #1D4ED8 !important;
        font-weight: 700 !important;
    }

    /* Divider */
    hr {
        border-color: #DBEAFE !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# --------------------------------
# 3. Load Saved Models and Files
# --------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

reg_model = joblib.load(
    os.path.join(BASE_DIR, "regression_model.pkl")
)

class_model = joblib.load(
    os.path.join(BASE_DIR, "classification_model.pkl")
)

feature_columns = joblib.load(
    os.path.join(BASE_DIR, "feature_columns.pkl")
)

data = pd.read_csv(
    os.path.join(BASE_DIR, "student-mat.csv"),
    sep=";"
)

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
# 5. Application Interface
# --------------------------------

st.markdown(
    """
    <div class="hero-banner">
        <h1>🎓 Student Performance Prediction System</h1>
        <p>Enter student academic, demographic, and lifestyle details below to predict final marks and Pass/Fail status.</p>
    </div>
    """,
    unsafe_allow_html=True
)

# --------------------------------
# 6. Student Input Form
# --------------------------------

input_columns = [
    col for col in data.columns if col != "G3"
]

with st.form("student_form"):

    st.subheader("Enter Student Details")

    cols = st.columns(3)
    inputs = []

    for idx, column in enumerate(input_columns):

        with cols[idx % 3]:

            if data[column].dtype == "object":

                options = sorted(
                    data[column].dropna().unique().tolist()
                )

                value = st.selectbox(
                    label=column,
                    options=options,
                    key=f"input_{column}"
                )

            else:

                minimum = int(data[column].min())
                maximum = int(data[column].max())
                default = int(data[column].median())

                if minimum < maximum:
                    value = st.number_input(
                        label=column,
                        min_value=minimum,
                        max_value=maximum,
                        value=default,
                        step=1,
                        key=f"input_{column}"
                    )
                else:
                    value = st.number_input(
                        label=column,
                        value=default,
                        step=1,
                        key=f"input_{column}"
                    )

            inputs.append(value)

    submit = st.form_submit_button(
        "Predict Performance",
        use_container_width=True
    )


# --------------------------------
# 7. Display Prediction Results
# --------------------------------

if submit:

    try:

        marks, result = predict_student(inputs)

        st.divider()

        st.subheader("Prediction Results")

        res_col1, res_col2 = st.columns(2)

        with res_col1:
            st.metric(
                label="Predicted Final Marks",
                value=f"{marks:.2f} / 20"
            )

        with res_col2:
            if result == "PASS":
                st.success("Student Result: PASS 🎉")
            else:
                st.error("Student Result: FAIL")

        st.info(
            "Note: Predictions are estimates based on "
            "the trained machine learning models."
        )

    except Exception as e:

        st.error(f"Prediction Error: {e}")
