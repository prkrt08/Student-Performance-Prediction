import streamlit as st
import pandas as pd
import joblib
import os

# Load saved models and files
reg_model = joblib.load("regression_model.pkl")
class_model = joblib.load("classification_model.pkl")
feature_columns = joblib.load("feature_columns.pkl")
data = pd.read_csv("student-mat.csv", sep=";")

# Create input fields
input_columns = [col for col in data.columns if col != "G3"]
inputs = []

for column in input_columns:
    if data[column].dtype == "object":
        options = sorted(data[column].dropna().unique().tolist())

        inputs.append(
           	st.selectbox(
                choices=options,
                value=options[0],
                label=column
            )
        )
    else:
        minimum = int(data[column].min())
        maximum = int(data[column].max())
        default = int(data[column].median())

        inputs.append(
            st.Slider(
                minimum=minimum,
                maximum=maximum,
                value=default,
                step=1,
                label=column
            )
        )

# Prediction function
def predict(*values):
    input_data = dict(zip(input_columns, values))

    student = pd.DataFrame([input_data])
    student = pd.get_dummies(
        student, drop_first=True, dtype=int
    )
    student = student.reindex(
        columns=feature_columns, fill_value=0
    )

    marks = reg_model.predict(student)[0]
    result = class_model.predict(student)[0]

    status = "PASS" if result == 1 else "FAIL"

    return round(float(marks), 2), status

# Create Gradio application
st.title("Student Performance Prediction System")

st.write(
    "Enter student details to predict final marks and Pass/Fail status."
)

with st.form("student_form"):
    st.subheader("Enter Student Details")

    # Your existing input fields
    # Example: inputs = [...]

    submit = st.form_submit_button("Predict Performance")

if submit:
    marks, result = predict(*inputs)

    st.subheader("Prediction Results")

    st.success(f"Predicted Final Marks: {marks:.2f} / 20")

    if result == "PASS":
        st.success("Pass/Fail Result: PASS")
    else:
        st.error("Pass/Fail Result: FAIL")

# Start server
demo.launch(
    server_name="0.0.0.0",
    server_port=int(os.environ.get("PORT", 7860))
)
