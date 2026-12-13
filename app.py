
import streamlit as st
import pandas as pd
import joblib

# -------------------------------
# 1. Page Configuration
# -------------------------------

st.set_page_config(
    page_title="Student Performance Prediction",
    page_icon="🎓"
)

# -------------------------------
# 2. Load Saved Files
# -------------------------------

reg_model = joblib.load("regression_model.pkl")
class_model = joblib.load("classification_model.pkl")
feature_columns = joblib.load("feature_columns.pkl")

data = pd.read_csv("student-mat.csv", sep=";")

# -------------------------------
# 3. Website Heading
# -------------------------------

st.title("🎓 Student Performance Prediction System")

st.write(
    "Enter student details to predict final marks "
    "and Pass/Fail status."
)

# -------------------------------
# 4. Create Input Form
# -------------------------------

input_data = {}

with st.form("student_form"):

    st.subheader("Enter Student Details")

    for column in data.columns:

        # Skip final grade because it is the output
        if column == "G3":
            continue

        # Dropdown for categorical variables
        if data[column].dtype == "object":

            options = sorted(
                data[column].dropna().unique().tolist()
            )

            input_data[column] = st.selectbox(
                column,
                ["Select an option"] + options,
                index=0
            )

        # Empty number input for numerical variables
        else:

            minimum = int(data[column].min())
            maximum = int(data[column].max())

            input_data[column] = st.number_input(
                column,
                min_value=minimum,
                max_value=maximum,
                value=None,
                placeholder="Enter value",
                step=1
            )

    submit = st.form_submit_button("Predict Performance")

# -------------------------------
# 5. Prediction
# -------------------------------

if submit:

    # Check whether all fields are completed
    if any(
        value is None or value == "Select an option"
        for value in input_data.values()
    ):

        st.warning("Please fill in all student details.")

    else:

        # Convert input into DataFrame
        student = pd.DataFrame([input_data])

        # Keep the same categories used during training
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

        # Convert categorical values into numerical columns
        student = pd.get_dummies(
            student,
            drop_first=True,
            dtype=int
        )

        # Match the exact training columns
        student = student.reindex(
            columns=feature_columns,
            fill_value=0
        )

        # -------------------------------
        # 6. Make Predictions
        # -------------------------------

        marks = reg_model.predict(student)[0]
        result = class_model.predict(student)[0]

        # -------------------------------
        # 7. Display Results
        # -------------------------------

        st.subheader("Prediction Results")

        st.success(
            f"Predicted Final Marks: {marks:.2f} / 20"
        )

        if result == 1:

            st.success("Student Result: PASS")

        else:

            st.error("Student Result: FAIL")

