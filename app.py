import os
import joblib
import pandas as pd
import streamlit as st

# --------------------------------
# 1. Page Configuration
# --------------------------------

st.set_page_config(
    page_title="EduMetric — Student Performance Prediction",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --------------------------------
# 2. Field Metadata & Display Mappings
# --------------------------------

FIELD_LABELS = {
    "school": "School Name",
    "sex": "Gender",
    "age": "Age",
    "address": "Home Address Type",
    "famsize": "Family Size",
    "Pstatus": "Parents' Living Status",
    "Medu": "Mother's Education Level",
    "Fedu": "Father's Education Level",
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
    "higher": "Interest in Higher Education",
    "internet": "Internet Access at Home",
    "romantic": "Romantic Relationship",
    "famrel": "Family Relationship Quality",
    "freetime": "Free Time After School",
    "goout": "Going Out with Friends",
    "Dalc": "Workday Alcohol Consumption",
    "Walc": "Weekend Alcohol Consumption",
    "health": "Current Health Status",
    "absences": "School Absences",
    "G1": "First Period Examination Marks",
    "G2": "Second Period Examination Marks",
}

FIELD_PLACEHOLDERS = {
    "school": "Select School",
    "sex": "Select Gender",
    "address": "Select Address Type",
    "famsize": "Select Family Size",
    "Pstatus": "Select Living Status",
    "Medu": "Select Mother's Education",
    "Fedu": "Select Father's Education",
    "Mjob": "Select Mother's Occupation",
    "Fjob": "Select Father's Occupation",
    "reason": "Select Reason for Choosing School",
    "guardian": "Select Guardian",
    "schoolsup": "Select School Educational Support",
    "famsup": "Select Family Educational Support",
    "paid": "Select Extra Paid Classes Option",
    "activities": "Select Extracurricular Activities Option",
    "nursery": "Select Nursery Attendance Option",
    "higher": "Select Higher Education Interest",
    "internet": "Select Home Internet Access",
    "romantic": "Select Relationship Status",
}

OPTION_LABELS = {
    "school": {
        "GP": "Gabriel Pereira School",
        "MS": "Mousinho da Silveira School",
    },
    "sex": {
        "F": "Female",
        "M": "Male",
    },
    "address": {
        "U": "Urban",
        "R": "Rural",
    },
    "famsize": {
        "GT3": "Greater than 3 Members",
        "LE3": "3 or Fewer Members",
    },
    "Pstatus": {
        "T": "Living Together",
