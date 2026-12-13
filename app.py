
import streamlit as st
import pandas as pd
import joblib
import os

# Page configuration
st.set_page_config(
    page_title="Student Performance Prediction",
    page_icon="🎓"
)

# Get current directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Load saved models and files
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

# Prediction function
def predict(values):

    input_columns = [
        col for col in data.columns if col != "G3"
    ]

    input_data = dict(zip(input_columns, values))

    student = pd.DataFrame([input_data])

    student = pd.get_dummies(
        student,
        drop_first=True,
        dtype=int
    )

    student = student.reindex(
        columns=feature_columns,
        fill_value=0
    )

    marks = reg_model.predict(student)[0]

    result = class_model.predict(student)[0]

    status = "PASS" if result == 1 else "FAIL"

    return round(float(marks), 2), status


# Application title
st.title("🎓 Student Performance Prediction System")

st.write(
    "Enter student details to predict final marks and Pass/Fail status."
)

# Create input form
with st.form("student_form"):

    st.subheader("Enter Student Details")

    input_columns = [
        col for col in data.columns if col != "G3"
    ]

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
        "Predict Performance"
    )


# Display predictions
if submit:

    marks, result = predict(inputs)

    st.subheader("Prediction Results")

    st.success(
        f"Predicted Final Marks: {marks:.2f} / 20"
    )

    if result == "PASS":

        st.success("Student Result: PASS")

    else:

        st.error("Student Result: FAIL")

demo.launch(
    server_name="0.0.0.0",
    server_port=int(os.environ.get("PORT", 7860))
)
