
import streamlit as st
import pandas as pd
import joblib

# -------------------------------
# 1. Page Configuration
# -------------------------------

st.set_page_config(
    page_title="Student Performance Prediction",
    page_icon="🎓",
    layout="centered"
)

# -------------------------------
# 2. Custom Styling
# -------------------------------

st.markdown("""
<style>

/* Disable manual typing in numerical inputs */

.stNumberInput input {
    pointer-events: none !important;
    user-select: none !important;
    caret-color: transparent !important;
}

/* Keep plus and minus buttons clickable */

.stNumberInput button {
    pointer-events: auto !important;
    cursor: pointer !important;
}

/* Numerical input button icons */

.stNumberInput button svg {
    color: #111827 !important;
    fill: #111827 !important;
}

</style>
""", unsafe_allow_html=True)

# -------------------------------
# 3. Load Saved Files
# -------------------------------

regression_model = joblib.load("regression_model.pkl")
classification_model = joblib.load("classification_model.pkl")
feature_columns = joblib.load("feature_columns.pkl")

data = pd.read_csv("student-mat.csv", sep=";")

# -------------------------------
# 4. Website Heading
# -------------------------------

st.title("🎓 Student Performance Prediction System")

st.write(
    "Enter student details to predict final marks "
    "and Pass/Fail status."
)

# -------------------------------
# 5. Full Field Names
# -------------------------------

field_names = {
    "school": "School",
    "sex": "Sex",
    "age": "Age",
    "address": "Address",
    "famsize": "Family Size",
    "Pstatus": "Parents' Living Status",
    "Medu": "Mother's Education",
    "Fedu": "Father's Education",
    "Mjob": "Mother's Occupation",
    "Fjob": "Father's Occupation",
    "reason": "Reason for Choosing School",
    "guardian": "Guardian",
    "traveltime": "Travel Time to School",
    "studytime": "Weekly Study Time",
    "failures": "Previous Class Failures",
    "schoolsup": "School Educational Support",
    "famsup": "Family Educational Support",
    "paid": "Extra Paid Classes",
    "activities": "Extracurricular Activities",
    "nursery": "Nursery School Attendance",
    "higher": "Higher Education Interest",
    "internet": "Internet Access",
    "romantic": "Romantic Relationship",
    "famrel": "Family Relationship Quality",
    "freetime": "Free Time",
    "goout": "Going Out with Friends",
    "Dalc": "Workday Alcohol Consumption",
    "Walc": "Weekend Alcohol Consumption",
    "health": "Current Health Status",
    "absences": "School Absences",
    "G1": "First Period Grade",
    "G2": "Second Period Grade"
}

# -------------------------------
# 6. Create Input Form
# -------------------------------

input_data = {}

with st.form("student_form"):

    st.subheader("Enter Student Details")

    for column in data.columns:

        # Skip final grade because it is the output
        if column == "G3":
            continue

        field_label = field_names.get(
            column,
            column.replace("_", " ").title()
        )

        # Dropdown for categorical variables
        if data[column].dtype == "object":

            options = sorted(
                data[column].dropna().unique().tolist()
            )

            input_data[column] = st.selectbox(
                field_label,
                ["Select an option"] + options,
                index=0
            )

        # Numerical input fields
        else:

            minimum = int(data[column].min())
            maximum = int(data[column].max())

            input_data[column] = st.number_input(
                field_label,
                min_value=minimum,
                max_value=maximum,
                value=None,
                placeholder=f"Use + and - buttons",
                step=1,
                help=f"Valid range: {minimum} to {maximum}"
            )

            st.caption(
                f"Valid values: {minimum} to {maximum}"
            )

    submit = st.form_submit_button(
        "Predict Performance",
        use_container_width=True
    )

# -------------------------------
# 7. Prediction
# -------------------------------

if submit:

    # Check empty fields
    empty_fields = [
        column
        for column, value in input_data.items()
        if value is None or value == "Select an option"
    ]

    if empty_fields:

        st.warning(
            "Please complete all fields before prediction."
        )

        st.write("Missing fields:")

        for field in empty_fields:
            st.write(f"- {field_names.get(field, field)}")

    else:

        # Convert input into DataFrame
        student = pd.DataFrame([input_data])

        # Convert categorical columns consistently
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

        # Match training features
        student = student.reindex(
            columns=feature_columns,
            fill_value=0
        )

        # -------------------------------
        # 8. Make Predictions
        # -------------------------------

        try:

            marks = regression_model.predict(student)[0]
            result = classification_model.predict(student)[0]

        except Exception as error:

            st.error(f"Prediction error: {error}")
            st.stop()

        # -------------------------------
        # 9. Display Results
        # -------------------------------

        st.subheader("Prediction Results")

        st.success(
            f"Predicted Final Marks: {marks:.2f} / 20"
        )

        if result == 1:

            st.success("Student Result: PASS")

        else:

            st.error("Student Result: FAIL")
