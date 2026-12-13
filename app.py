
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
# 2. Load Saved Models and Files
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
# 3. Prediction Function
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
# 4. Application Interface
# --------------------------------

st.title("🎓 Student Performance Prediction System")

st.write(
    "Enter student details to predict final marks "
    "and Pass/Fail status."
)

st.divider()

# --------------------------------
# 5. Student Input Form
# --------------------------------

input_columns = [
    col for col in data.columns if col != "G3"
]

with st.form("student_form"):

    st.subheader("Enter Student Details")

    inputs = []

    for column in input_columns:

        if data[column].dtype == "object":

            options = sorted(
                data[column].dropna().unique().tolist()
            )

            value = st.selectbox(
                label=column,
                options=options
            )

        else:

            minimum = int(data[column].min())
            maximum = int(data[column].max())
            default = int(data[column].median())

            value = st.slider(
                label=column,
                min_value=minimum,
                max_value=maximum,
                value=default,
                step=1
            )

        inputs.append(value)

    submit = st.form_submit_button(
        "Predict Performance",
        use_container_width=True
    )


# --------------------------------
# 6. Display Prediction Results
# --------------------------------

if submit:

    try:

        marks, result = predict_student(inputs)

        st.divider()

        st.subheader("Prediction Results")

        st.metric(
            label="Predicted Final Marks",
            value=f"{marks:.2f} / 20"
        )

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

