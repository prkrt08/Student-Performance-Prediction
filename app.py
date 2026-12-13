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
# 2. Custom CSS (Enterprise Blue & White + Transparent Border-Only Selectboxes)
# --------------------------------

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    /* Force clean light theme across entire app regardless of system dark mode */
    html, body, [class*="css"], [data-testid="stAppViewContainer"], [data-testid="stMain"] {
        font-family: 'Plus Jakarta Sans', sans-serif !important;
        background-color: #F4F7FB !important;
        color: #0F172A !important;
    }

    /* Hide default Streamlit chrome */
    header[data-testid="stHeader"] {
        background: transparent !important;
    }
    #MainMenu, footer {
        visibility: hidden;
    }

    /* Main container spacing */
    .block-container {
        padding-top: 2rem !important;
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
        border: 1px solid #E2E8F0;
        margin-bottom: 1.5rem;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.03);
    }
    .brand-logo {
        font-weight: 800;
        font-size: 1.15rem;
        color: #0D47A1;
        letter-spacing: -0.3px;
    }
    .brand-badge {
        background: #EFF6FF;
        color: #1D4ED8;
        font-size: 0.78rem;
        font-weight: 700;
        padding: 0.3rem 0.8rem;
        border-radius: 999px;
        border: 1px solid #BFDBFE;
    }

    /* Professional Hero Header */
    .hero-banner {
        background: linear-gradient(125deg, #0A2540 0%, #0D47A1 55%, #1E88E5 100%);
        padding: 2.5rem 2.8rem;
        border-radius: 16px;
        color: #FFFFFF;
        box-shadow: 0 12px 28px rgba(13, 71, 161, 0.16);
        margin-bottom: 2rem;
    }
    .hero-banner h1 {
        color: #FFFFFF !important;
        font-size: 2.15rem !important;
        font-weight: 800 !important;
        margin: 0 0 0.5rem 0 !important;
        letter-spacing: -0.6px;
    }
    .hero-banner p {
        color: #DBEAFE !important;
        font-size: 1.02rem !important;
        margin: 0 !important;
        max-width: 720px;
        line-height: 1.55;
    }

    /* Main Form Card */
    div[data-testid="stForm"] {
        background-color: #FFFFFF !important;
        border: 1px solid #E2E8F0 !important;
        border-radius: 16px !important;
        padding: 2.2rem 2.5rem !important;
        box-shadow: 0 6px 24px rgba(15, 23, 42, 0.05) !important;
    }

    /* Section Titles */
    h2, h3 {
        color: #0A2540 !important;
        font-weight: 700 !important;
        letter-spacing: -0.3px;
    }

    /* Input Field Labels */
    label[data-testid="stWidgetLabel"] p {
        color: #1E3A8A !important;
        font-weight: 600 !important;
        font-size: 0.88rem !important;
        margin-bottom: 0.25rem !important;
    }

    /* ============================================================
       TRANSPARENT SELECT BOX (NO DARK GRAY BACKGROUND, BORDER ONLY)
       ============================================================ */
    div[data-testid="stSelectbox"] > div,
    div[data-baseweb="select"],
    div[data-baseweb="select"] > div,
    div[data-baseweb="select"] > div > div {
        background: transparent !important;
        background-color: transparent !important;
        color: #0F172A !important;
    }

    /* Outer border of select box */
    div[data-baseweb="select"] > div {
        border: 1.5px solid #2563EB !important;
        border-radius: 8px !important;
        min-height: 42px !important;
        box-shadow: none !important;
        transition: border-color 0.2s ease, box-shadow 0.2s ease !important;
    }

    div[data-baseweb="select"] > div:hover,
    div[data-baseweb="select"] > div:focus-within {
        border-color: #0D47A1 !important;
        box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.14) !important;
        background: transparent !important;
        background-color: transparent !important;
    }

    /* Selected text & dropdown arrow inside selectbox */
    div[data-baseweb="select"] span,
    div[data-baseweb="select"] input {
        color: #0F172A !important;
        font-weight: 500 !important;
        background: transparent !important;
        background-color: transparent !important;
    }
    div[data-baseweb="select"] svg {
        fill: #2563EB !important;
        color: #2563EB !important;
    }

    /* Dropdown Menu Popup List (White & Blue instead of dark gray) */
    div[data-baseweb="popover"],
    div[data-baseweb="popover"] > div,
    ul[role="listbox"] {
        background-color: #FFFFFF !important;
        border: 1px solid #BFDBFE !important;
        border-radius: 10px !important;
        box-shadow: 0 10px 25px rgba(15, 23, 42, 0.1) !important;
    }
    ul[role="listbox"] li {
        background-color: #FFFFFF !important;
        color: #0F172A !important;
        font-weight: 500 !important;
    }
    ul[role="listbox"] li:hover,
    ul[role="listbox"] li[aria-selected="true"] {
        background-color: #EFF6FF !important;
        color: #1D4ED8 !important;
        font-weight: 600 !important;
    }

    /* ============================================================
       NUMBER INPUT & +/- STEPPER BUTTONS (WHITE & BLUE)
       ============================================================ */
    div[data-testid="stNumberInput"] > div,
    div[data-testid="stNumberInput"] div[data-baseweb="input"] {
        background-color: #FFFFFF !important;
        border: 1.5px solid #2563EB !important;
        border-radius: 8px !important;
        min-height: 42px !important;
    }
    div[data-testid="stNumberInput"] input {
        background-color: transparent !important;
        color: #0F172A !important;
        font-weight: 600 !important;
    }
    div[data-testid="stNumberInput"] button {
        background-color: #EFF6FF !important;
        color: #1D4ED8 !important;
        border-left: 1px solid #BFDBFE !important;
        transition: all 0.15s ease !important;
    }
    div[data-testid="stNumberInput"] button:hover {
        background-color: #2563EB !important;
        color: #FFFFFF !important;
    }
    div[data-testid="stNumberInput"] button svg {
        fill: currentColor !important;
    }

    /* ============================================================
       SUBMIT BUTTON (PROFESSIONAL BLUE CTA)
       ============================================================ */
    div[data-testid="stFormSubmitButton"] button {
        background: linear-gradient(135deg, #1D4ED8 0%, #2563EB 100%) !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 0.85rem 2rem !important;
        font-size: 1.05rem !important;
        font-weight: 700 !important;
        letter-spacing: 0.2px;
        box-shadow: 0 6px 18px rgba(37, 99, 235, 0.28) !important;
        transition: all 0.2s ease !important;
        margin-top: 1rem;
    }
    div[data-testid="stFormSubmitButton"] button:hover {
        background: linear-gradient(135deg, #0D47A1 0%, #1D4ED8 100%) !important;
        box-shadow: 0 8px 22px rgba(13, 71, 161, 0.38) !important;
        transform: translateY(-1px);
    }

    /* Result Metric Card */
    div[data-testid="stMetric"] {
        background-color: #FFFFFF !important;
        border: 1px solid #BFDBFE !important;
        border-left: 6px solid #2563EB !important;
        border-radius: 12px !important;
        padding: 1.3rem 1.5rem !important;
        box-shadow: 0 4px 14px rgba(15, 23, 42, 0.05) !important;
    }
    div[data-testid="stMetricLabel"] p {
        color: #475569 !important;
        font-weight: 600 !important;
    }
    div[data-testid="stMetricValue"] div {
        color: #0D47A1 !important;
        font-weight: 800 !important;
    }
</style>
""", unsafe_allow_html=True)

# --------------------------------
# 3. Load Saved Models and Files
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
<div class="top-navbar">
    <div class="brand-logo">🎓 EduPredict Analytics</div>
    <div class="brand-badge">ML Predictive Portal</div>
</div>

<div class="hero-banner">
    <h1>Student Performance Prediction System</h1>
    <p>Configure academic history, family background, and study metrics below to generate an instant final grade forecast and Pass/Fail evaluation.</p>
</div>
""", unsafe_allow_html=True)

# --------------------------------
# 6. Student Input Form
# --------------------------------

input_columns = [
    col for col in data.columns if col != "G3"
]

with st.form("student_form"):

    st.subheader("Student Profile & Academic Parameters")
    st.caption("Select categorical options from the transparent dropdowns and use the - / + controls to adjust numerical metrics.")
    st.markdown("---")

    inputs = []
    cols = st.columns(3, gap="large")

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
        "Generate Performance Prediction",
        use_container_width=True
    )


# --------------------------------
# 7. Display Prediction Results
# --------------------------------

if submit:

    try:

        marks, result = predict_student(inputs)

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

            st.info(
                "Note: Forecasts are statistical estimates generated by the trained regression and classification models."
            )

    except Exception as e:

        st.error(f"Prediction Error: {e}")
