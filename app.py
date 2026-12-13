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
# 2. Custom CSS (Blue & White Theme + Transparent Selectboxes)
# --------------------------------

st.markdown("""
<style>
    /* Import clean modern font */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    /* Main App Background: Soft Ice-Blue to White Gradient */
    .stApp {
        background: linear-gradient(180deg, #F0F6FF 0%, #FFFFFF 45%, #F8FAFC 100%);
        color: #0F172A;
    }

    /* Hide default Streamlit top header bar decoration */
    header[data-testid="stHeader"] {
        background: transparent;
    }

    /* Custom Hero Banner */
    .hero-banner {
        background: linear-gradient(135deg, #0D47A1 0%, #1976D2 60%, #2196F3 100%);
        padding: 2.2rem 2.5rem;
        border-radius: 16px;
        color: #FFFFFF;
        box-shadow: 0 10px 25px rgba(13, 71, 161, 0.15);
        margin-bottom: 1.8rem;
    }
    .hero-banner h1 {
        color: #FFFFFF !important;
        font-size: 2.1rem;
        font-weight: 700;
        margin: 0 0 0.4rem 0;
        letter-spacing: -0.5px;
    }
    .hero-banner p {
        color: #E3F2FD !important;
        font-size: 1.05rem;
        margin: 0;
        font-weight: 400;
    }

    /* Form Container Card Styling */
    div[data-testid="stForm"] {
        background-color: #FFFFFF;
        border: 1px solid #DBEAFE;
        border-radius: 16px;
        padding: 2rem;
        box-shadow: 0 4px 20px rgba(30, 64, 175, 0.06);
    }

    /* Section Headings */
    h2, h3 {
        color: #0D47A1 !important;
        font-weight: 700 !important;
    }

    /* Input Labels */
    label[data-testid="stWidgetLabel"] p {
        color: #1E3A8A !important;
        font-weight: 600 !important;
        font-size: 0.9rem !important;
        text-transform: capitalize;
    }

    /* TRANSPARENT SELECTBOX STYLING */
    div[data-baseweb="select"] > div {
        background-color: transparent !important;
        border: 1.5px solid #93C5FD !important;
        border-radius: 8px !important;
        color: #0F172A !important;
        transition: all 0.2s ease;
    }
    div[data-baseweb="select"] > div:hover {
        border-color: #1D4ED8 !important;
        box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.12) !important;
    }
    /* Ensure selectbox text and dropdown arrow match blue theme */
    div[data-baseweb="select"] span,
    div[data-baseweb="select"] div {
        background-color: transparent !important;
        color: #0F172A !important;
    }
    div[data-baseweb="select"] svg {
        fill: #1D4ED8 !important;
    }

    /* NUMBER INPUT & +/- STEPPER BUTTONS STYLING */
    div[data-testid="stNumberInput"] > div {
        background-color: #FFFFFF !important;
        border: 1.5px solid #93C5FD !important;
        border-radius: 8px !important;
        transition: all 0.2s ease;
    }
    div[data-testid="stNumberInput"] > div:focus-within {
        border-color: #1D4ED8 !important;
        box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.12) !important;
    }
    div[data-testid="stNumberInput"] input {
        color: #0F172A !important;
        font-weight: 600 !important;
    }
    /* +/- Stepper Buttons */
    div[data-testid="stNumberInput"] button {
        background-color: #EFF6FF !important;
        color: #1D4ED8 !important;
        border-left: 1px solid #DBEAFE !important;
        transition: background-color 0.2s ease;
    }
    div[data-testid="stNumberInput"] button:hover {
        background-color: #1D4ED8 !important;
        color: #FFFFFF !important;
    }

    /* Primary Submit Button Styling */
    div[data-testid="stFormSubmitButton"] button {
        background: linear-gradient(135deg, #1565C0 0%, #1E88E5 100%) !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 0.75rem 1.5rem !important;
        font-size: 1.05rem !important;
        font-weight: 600 !important;
        letter-spacing: 0.3px;
        box-shadow: 0 4px 14px rgba(21, 101, 192, 0.3) !important;
        transition: all 0.25s ease !important;
        margin-top: 1rem;
    }
    div[data-testid="stFormSubmitButton"] button:hover {
        background: linear-gradient(135deg, #0D47A1 0%, #1565C0 100%) !important;
        box-shadow: 0 6px 20px rgba(13, 71, 161, 0.4) !important;
        transform: translateY(-1px);
    }

    /* Metric Card Styling */
    div[data-testid="stMetric"] {
        background-color: #FFFFFF;
        border: 1.5px solid #BFDBFE;
        border-left: 6px solid #1D4ED8;
        border-radius: 12px;
        padding: 1.2rem 1.5rem;
        box-shadow: 0 4px 12px rgba(29, 78, 216, 0.08);
    }
    div[data-testid="stMetricLabel"] p {
        color: #475569 !important;
        font-weight: 600 !important;
    }
    div[data-testid="stMetricValue"] div {
        color: #0D47A1 !important;
        font-weight: 700 !important;
    }
</style>
""", unsafe_allow_html=True)

# --------------------------------
# 3. Load Saved Models and Files (Cached for Fast Interaction)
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

st.markdown("""
<div class="hero-banner">
    <h1>🎓 Student Performance Prediction System</h1>
    <p>Enter student academic, demographic, and lifestyle metrics below to forecast final grades and Pass/Fail status.</p>
</div>
""", unsafe_allow_html=True)

# --------------------------------
# 6. Student Input Form
# --------------------------------

input_columns = [
    col for col in data.columns if col != "G3"
]

with st.form("student_form"):

    st.subheader("📋 Enter Student Details")
    st.caption("Use the dropdown menus for categories and the **- / +** buttons to adjust numerical values.")
    st.markdown("---")

    inputs = []

    # Arrange inputs cleanly in a 3-column professional grid
    cols = st.columns(3, gap="medium")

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

                # Number input with built-in - and + buttons
                value = st.number_input(
                    label=column,
                    min_value=minimum,
                    max_value=maximum,
                    value=default,
                    step=1,
                    key=f"input_{column}"
                )

            inputs.append(value)

    st.markdown("<br>", unsafe_allow_html=True)
    submit = st.form_submit_button(
        "Predict Student Performance",
        use_container_width=True
    )


# --------------------------------
# 7. Display Prediction Results
# --------------------------------

if submit:

    try:

        marks, result = predict_student(inputs)

        st.markdown("<br>", unsafe_allow_html=True)
        st.subheader("📊 Prediction Results")

        res_col1, res_col2 = st.columns([1, 2], gap="medium")

        with res_col1:
            st.metric(
                label="Predicted Final Marks (G3)",
                value=f"{marks:.2f} / 20"
            )

        with res_col2:
            if result == "PASS":
                st.success("### Student Result: PASS 🎉\nThe student is projected to meet the passing criteria based on the provided inputs.")
            else:
                st.error("### Student Result: FAIL ⚠️\nThe student is at risk of falling below the passing threshold.")

            st.info(
                "Note: Predictions are statistical estimates generated by the trained regression and classification models."
            )

    except Exception as e:

        st.error(f"Prediction Error: {e}")
    except Exception as e:

        st.error(f"Prediction Error: {e}")

