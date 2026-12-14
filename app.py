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
        "A": "Living Apart",
    },
    "Medu": {
        0: "No Formal Education",
        1: "Primary Education (Up to 4th Grade)",
        2: "Middle School (5th to 9th Grade)",
        3: "Secondary Education",
        4: "Higher Education",
    },
    "Fedu": {
        0: "No Formal Education",
        1: "Primary Education (Up to 4th Grade)",
        2: "Middle School (5th to 9th Grade)",
        3: "Secondary Education",
        4: "Higher Education",
    },
    "Mjob": {
        "at_home": "At Home",
        "health": "Healthcare",
        "other": "Other",
        "services": "Civil Services",
        "teacher": "Teacher",
    },
    "Fjob": {
        "at_home": "At Home",
        "health": "Healthcare",
        "other": "Other",
        "services": "Civil Services",
        "teacher": "Teacher",
    },
    "reason": {
        "course": "Course Preference",
        "home": "Close to Home",
        "other": "Other",
        "reputation": "School Reputation",
    },
    "guardian": {
        "mother": "Mother",
        "father": "Father",
        "other": "Other",
    },
    "schoolsup": {"yes": "Yes", "no": "No"},
    "famsup": {"yes": "Yes", "no": "No"},
    "paid": {"yes": "Yes", "no": "No"},
    "activities": {"yes": "Yes", "no": "No"},
    "nursery": {"yes": "Yes", "no": "No"},
    "higher": {"yes": "Yes", "no": "No"},
    "internet": {"yes": "Yes", "no": "No"},
    "romantic": {"yes": "Yes", "no": "No"},
}

FIELD_HELP = {
    "age": "Student age in years.",
    "traveltime": "1: Under 15 minutes, 2: 15 to 30 minutes, 3: 30 minutes to 1 hour, 4: Over 1 hour.",
    "studytime": "1: Under 2 hours, 2: 2 to 5 hours, 3: 5 to 10 hours, 4: Over 10 hours per week.",
    "failures": "Number of past class failures.",
    "G1": "Score obtained in the first period examination (out of 20).",
    "G2": "Score obtained in the second period examination (out of 20).",
    "famrel": "Scale from 1 (Very Poor) to 5 (Excellent).",
    "freetime": "Scale from 1 (Very Low) to 5 (Very High).",
    "goout": "Scale from 1 (Very Low) to 5 (Very High).",
    "Dalc": "Scale from 1 (Very Low) to 5 (Very High).",
    "Walc": "Scale from 1 (Very Low) to 5 (Very High).",
    "health": "Scale from 1 (Very Poor) to 5 (Very Good).",
    "absences": "Total number of school absences.",
}

STEPS = [
    {
        "number": 1,
        "title": "Student and Family Information",
        "short_title": "Student & Family",
        "subtitle": "Provide basic demographic details, family background, and guardian information.",
        "icon": "👤",
        "columns": [
            "school",
            "sex",
            "age",
            "address",
            "famsize",
            "Pstatus",
            "Medu",
            "Fedu",
            "Mjob",
            "Fjob",
            "reason",
            "guardian",
        ],
    },
    {
        "number": 2,
        "title": "Academic Information",
        "short_title": "Academic Details",
        "subtitle": "Enter study habits, educational support, and previous examination marks.",
        "icon": "📚",
        "columns": [
            "traveltime",
            "studytime",
            "failures",
            "schoolsup",
            "famsup",
            "paid",
            "G1",
            "G2",
        ],
    },
    {
        "number": 3,
        "title": "Lifestyle and Personal Information",
        "short_title": "Lifestyle & Personal",
        "subtitle": "Share extracurricular involvement, personal habits, health, and attendance details.",
        "icon": "🌟",
        "columns": [
            "activities",
            "nursery",
            "higher",
            "internet",
            "romantic",
            "famrel",
            "freetime",
            "goout",
            "Dalc",
            "Walc",
            "health",
            "absences",
        ],
    },
]

DROPDOWN_NUMERIC_COLUMNS = {"Medu", "Fedu"}

# --------------------------------
# 3. Custom White & Light Blue SaaS Styling
# --------------------------------

st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

/* Global Page Styling */
html, body, .stApp {
    background: linear-gradient(180deg, #EFF6FF 0%, #F5F9FF 50%, #FFFFFF 100%) !important;
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif !important;
    color: #111827 !important;
}

/* ONLY EXISTING NAVBAR ICON COLORS — do not change navbar layout or background */
[data-testid="stHeader"] [data-testid="stToolbar"] button,
[data-testid="stHeader"] [data-testid="stToolbar"] a,
[data-testid="stHeader"] [data-testid="stHeaderActionElements"] button,
[data-testid="stHeader"] [data-testid="stHeaderActionElements"] a,
[data-testid="stToolbar"] button,
[data-testid="stToolbar"] a {
    color: #000000 !important;
}

[data-testid="stHeader"] [data-testid="stToolbar"] svg,
[data-testid="stHeader"] [data-testid="stHeaderActionElements"] svg,
[data-testid="stToolbar"] svg {
    color: #000000 !important;
    stroke: #000000 !important;
    fill: #000000 !important;
}

[data-testid="stHeader"] [data-testid="stToolbar"] svg *,
[data-testid="stHeader"] [data-testid="stHeaderActionElements"] svg *,
[data-testid="stToolbar"] svg * {
    stroke: #000000 !important;
    fill: #000000 !important;
}

/* Top Header, Toolbar & Sidebar Toggle Icons: Ensure Favorite, Edit, Share, GitHub, and Backward Arrow are pure black (#000000) */
#MainMenu { visibility: hidden; }
footer { visibility: hidden; }

[data-testid="stHeader"] {
    background: rgba(239, 246, 255, 0.88) !important;
    backdrop-filter: blur(6px);
}

/* Icon text, Material font icons ([data-testid="stIconMaterial"]), and inherited currentColor */
[data-testid="stHeaderActionElements"],
[data-testid="stHeaderActionElements"] *,
[data-testid="stHeaderActionElements"]:hover *,
[data-testid="stHeaderActionElements"]:focus-within *,
[data-testid="stToolbar"],
[data-testid="stToolbar"] *,
[data-testid="stToolbar"]:hover *,
[data-testid="stToolbar"]:focus-within *,
[data-testid="stToolbarActionButton"],
[data-testid="stToolbarActionButton"] *,
[data-testid="stToolbarActionButton"]:hover *,
[data-testid="stToolbarActionButton"]:focus *,
[data-testid="stToolbarActionButton"]:focus-visible *,
[data-testid="stToolbarActionButton"]:focus-within *,
[data-testid="stToolbarActionButton"]:active *,
[data-testid="stToolbarActionButton"][aria-selected="true"] *,
[data-testid="stToolbarActionButton"][aria-pressed="true"] *,
[data-testid="stToolbarActionButton"][aria-expanded="true"] *,
[data-testid="stToolbarActionButtonIcon"],
[data-testid="stToolbarActionButtonIcon"] *,
[data-testid="stActionButton"],
[data-testid="stActionButton"] *,
[data-testid="stActionButton"]:hover *,
[data-testid="stActionButton"]:focus *,
[data-testid="stActionButton"]:focus-visible *,
[data-testid="stActionButton"]:focus-within *,
[data-testid="stActionButton"]:active *,
[data-testid="stActionButton"][aria-selected="true"] *,
[data-testid="stActionButton"][aria-pressed="true"] *,
[data-testid="stActionButton"][aria-expanded="true"] *,
[data-testid="stActionButtonIcon"],
[data-testid="stActionButtonIcon"] *,
[data-testid="stAppDeployButton"],
[data-testid="stAppDeployButton"] *,
[data-testid="stAppDeployButton"]:hover *,
[data-testid="stAppDeployButton"]:focus-within *,
section[data-testid="stSidebar"] [data-testid="stSidebarCollapseButton"],
section[data-testid="stSidebar"] [data-testid="stSidebarCollapseButton"] *,
section[data-testid="stSidebar"] [data-testid="stSidebarCollapseButton"]:hover *,
section[data-testid="stSidebar"] [data-testid="stSidebarCollapseButton"]:focus *,
section[data-testid="stSidebar"] [data-testid="stSidebarCollapseButton"]:focus-visible *,
section[data-testid="stSidebar"] [data-testid="stSidebarCollapseButton"]:focus-within *,
section[data-testid="stSidebar"] [data-testid="stSidebarCollapseButton"]:active *,
section[data-testid="stSidebar"] [data-testid="stSidebarHeader"] button,
section[data-testid="stSidebar"] [data-testid="stSidebarHeader"] button *,
section[data-testid="stSidebar"] [data-testid="stSidebarHeader"] button:hover *,
section[data-testid="stSidebar"] [data-testid="stSidebarHeader"] button:focus *,
section[data-testid="stSidebar"] [data-testid="stSidebarHeader"] button:focus-visible *,
section[data-testid="stSidebar"] [data-testid="stSidebarHeader"] button:active *,
[data-testid="stHeader"] [data-testid="stExpandSidebarButton"],
[data-testid="stHeader"] [data-testid="stExpandSidebarButton"] *,
[data-testid="stHeader"] [data-testid="stExpandSidebarButton"]:hover *,
[data-testid="stHeader"] [data-testid="stExpandSidebarButton"]:focus *,
[data-testid="stHeader"] [data-testid="stExpandSidebarButton"]:focus-visible *,
[data-testid="stHeader"] [data-testid="stExpandSidebarButton"]:focus-within *,
[data-testid="stHeader"] [data-testid="stExpandSidebarButton"]:active *,
[data-testid="collapsedControl"],
[data-testid="collapsedControl"] *,
[data-testid="collapsedControl"]:hover *,
[data-testid="collapsedControl"]:focus *,
[data-testid="collapsedControl"]:focus-visible *,
[data-testid="collapsedControl"]:focus-within *,
[data-testid="collapsedControl"]:active * {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    opacity: 1 !important;
}

/* SVG fill for filled icons and un-attributed shapes (avoids filling fill="none" paths) */
[data-testid="stHeaderActionElements"] [fill]:not([fill="none"]),
[data-testid="stHeaderActionElements"] svg:not([fill="none"]):not([stroke]) path:not([fill="none"]):not([stroke]),
[data-testid="stToolbar"] [fill]:not([fill="none"]),
[data-testid="stToolbar"] svg:not([fill="none"]):not([stroke]) path:not([fill="none"]):not([stroke]),
[data-testid="stToolbarActionButton"] [fill]:not([fill="none"]),
[data-testid="stToolbarActionButton"] svg:not([fill="none"]):not([stroke]) path:not([fill="none"]):not([stroke]),
[data-testid="stToolbarActionButtonIcon"] [fill]:not([fill="none"]),
[data-testid="stActionButton"] [fill]:not([fill="none"]),
[data-testid="stActionButton"] svg:not([fill="none"]):not([stroke]) path:not([fill="none"]):not([stroke]),
[data-testid="stActionButtonIcon"] [fill]:not([fill="none"]),
[data-testid="stAppDeployButton"] [fill]:not([fill="none"]),
[data-testid="stAppDeployButton"] svg:not([fill="none"]):not([stroke]) path:not([fill="none"]):not([stroke]),
section[data-testid="stSidebar"] [data-testid="stSidebarCollapseButton"] [fill]:not([fill="none"]),
section[data-testid="stSidebar"] [data-testid="stSidebarCollapseButton"] svg:not([fill="none"]):not([stroke]) path:not([fill="none"]):not([stroke]),
section[data-testid="stSidebar"] [data-testid="stSidebarHeader"] button [fill]:not([fill="none"]),
section[data-testid="stSidebar"] [data-testid="stSidebarHeader"] button svg:not([fill="none"]):not([stroke]) path:not([fill="none"]):not([stroke]),
[data-testid="stHeader"] [data-testid="stExpandSidebarButton"] [fill]:not([fill="none"]),
[data-testid="stHeader"] [data-testid="stExpandSidebarButton"] svg:not([fill="none"]):not([stroke]) path:not([fill="none"]):not([stroke]),
[data-testid="collapsedControl"] [fill]:not([fill="none"]),
[data-testid="collapsedControl"] svg:not([fill="none"]):not([stroke]) path:not([fill="none"]):not([stroke]) {
    fill: #000000 !important;
    color: #000000 !important;
    opacity: 1 !important;
}

/* SVG stroke for stroked icons */
[data-testid="stHeaderActionElements"] [stroke]:not([stroke="none"]),
[data-testid="stToolbar"] [stroke]:not([stroke="none"]),
[data-testid="stToolbarActionButton"] [stroke]:not([stroke="none"]),
[data-testid="stToolbarActionButtonIcon"] [stroke]:not([stroke="none"]),
[data-testid="stActionButton"] [stroke]:not([stroke="none"]),
[data-testid="stActionButtonIcon"] [stroke]:not([stroke="none"]),
[data-testid="stAppDeployButton"] [stroke]:not([stroke="none"]),
section[data-testid="stSidebar"] [data-testid="stSidebarCollapseButton"] [stroke]:not([stroke="none"]),
section[data-testid="stSidebar"] [data-testid="stSidebarHeader"] button [stroke]:not([stroke="none"]),
[data-testid="stHeader"] [data-testid="stExpandSidebarButton"] [stroke]:not([stroke="none"]),
[data-testid="collapsedControl"] [stroke]:not([stroke="none"]) {
    stroke: #000000 !important;
    color: #000000 !important;
    opacity: 1 !important;
}

/* Force monochrome SVG/IMG icon graphics inside these specific icon elements to #000000 */
[data-testid="stHeaderActionElements"] svg,
[data-testid="stHeaderActionElements"] img,
[data-testid="stToolbar"] svg,
[data-testid="stToolbar"] img,
[data-testid="stToolbarActionButton"] svg,
[data-testid="stToolbarActionButton"] img,
[data-testid="stToolbarActionButtonIcon"] svg,
[data-testid="stActionButton"] svg,
[data-testid="stActionButton"] img,
[data-testid="stActionButtonIcon"] svg,
[data-testid="stAppDeployButton"] svg,
[data-testid="stAppDeployButton"] img,
section[data-testid="stSidebar"] [data-testid="stSidebarCollapseButton"] svg,
section[data-testid="stSidebar"] [data-testid="stSidebarHeader"] button svg,
[data-testid="stHeader"] [data-testid="stExpandSidebarButton"] svg,
[data-testid="collapsedControl"] svg {
    filter: brightness(0) !important;
    opacity: 1 !important;
}

/* App icons and select dropdown arrows only — preserve backgrounds and layout */
section.main button svg,
section.main a svg,
section.main [role="button"] svg,
section[data-testid="stSidebar"] button svg,
section[data-testid="stSidebar"] a svg,
div[data-baseweb="select"] svg,
div[data-testid="stSelectbox"] svg,
div[data-testid="stMultiSelect"] svg,
[data-testid="stIconMaterial"] {
    color: #000000 !important;
    fill: #000000 !important;
    stroke: #000000 !important;
    opacity: 1 !important;
}

div[data-baseweb="select"] svg,
div[data-testid="stSelectbox"] svg,
div[data-testid="stMultiSelect"] svg {
    filter: brightness(0) !important;
}

.block-container {
    max-width: 1120px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}

/* Force crisp dark text across markdown containers */
div[data-testid="stMarkdownContainer"],
div[data-testid="stMarkdownContainer"] p,
div[data-testid="stMarkdownContainer"] li,
div[data-testid="stMarkdownContainer"] span {
    color: #1F2937;
}

/* Sidebar Styling */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #F0F7FF 0%, #FFFFFF 100%) !important;
    border-right: 1px solid #93C5FD !important;
}

section[data-testid="stSidebar"] div[data-testid="stMarkdownContainer"] p,
section[data-testid="stSidebar"] div[data-testid="stMarkdownContainer"] span,
section[data-testid="stSidebar"] label {
    color: #111827 !important;
}

.sidebar-brand {
    display: flex;
    align-items: center;
    gap: 0.75rem;
    padding: 0.9rem 1rem;
    background: linear-gradient(135deg, #DBEAFE 0%, #BFDBFE 100%);
    border: 1px solid #93C5FD;
    border-radius: 14px;
    box-shadow: 0 6px 16px rgba(59, 130, 246, 0.12);
    margin-bottom: 1.25rem;
}

.sidebar-logo-icon {
    width: 40px;
    height: 40px;
    border-radius: 10px;
    background: #FFFFFF;
    border: 1px solid #93C5FD;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.25rem;
    color: #1D4ED8 !important;
    flex-shrink: 0;
}

.sidebar-brand-text h2 {
    margin: 0 !important;
    padding: 0 !important;
    font-size: 1.15rem !important;
    font-weight: 700 !important;
    color: #0F172A !important;
    line-height: 1.2 !important;
}

.sidebar-brand-text span {
    font-size: 0.78rem !important;
    color: #1E3A8A !important;
    font-weight: 600 !important;
}

.sidebar-section-title {
    font-size: 0.75rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: #1E3A8A !important;
    margin: 1.1rem 0 0.6rem 0;
}

.sidebar-step-item {
    display: flex;
    align-items: center;
    gap: 0.7rem;
    padding: 0.65rem 0.8rem;
    border-radius: 10px;
    margin-bottom: 0.45rem;
    border: 1px solid #BFDBFE;
    background: #FFFFFF;
    transition: all 0.2s ease;
}

.sidebar-step-item.active {
    border-color: #60A5FA;
    background: #DBEAFE;
    box-shadow: 0 2px 8px rgba(96, 165, 250, 0.2);
}

.sidebar-step-item.completed {
    border-color: #93C5FD;
    background: #EFF6FF;
}

.sidebar-step-badge {
    width: 26px;
    height: 26px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 0.78rem;
    font-weight: 700;
    flex-shrink: 0;
    background: #EFF6FF;
    border: 1px solid #93C5FD;
    color: #1E3A8A !important;
}

.sidebar-step-item.active .sidebar-step-badge {
    background: #60A5FA;
    border-color: #3B82F6;
    color: #0F172A !important;
}

.sidebar-step-item.completed .sidebar-step-badge {
    background: #16A34A;
    border-color: #16A34A;
    color: #FFFFFF !important;
}

.sidebar-step-label {
    font-size: 0.86rem;
    font-weight: 600;
    color: #111827 !important;
    line-height: 1.25;
}

.sidebar-step-sub {
    font-size: 0.74rem;
    color: #475569 !important;
}

.sidebar-info-card {
    background: #EFF6FF;
    border: 1px solid #93C5FD;
    border-radius: 12px;
    padding: 0.9rem 1rem;
    margin-top: 0.75rem;
    box-shadow: 0 2px 10px rgba(59, 130, 246, 0.06);
}

.sidebar-info-card p {
    margin: 0 !important;
    font-size: 0.82rem !important;
    line-height: 1.5 !important;
    color: #1E293B !important;
}

/* Top Brand Hero Header (Soft Light Blue) */
.hero-card {
    background: linear-gradient(135deg, #EFF6FF 0%, #DBEAFE 55%, #BFDBFE 100%);
    border-radius: 18px;
    padding: 1.9rem 2.25rem;
    margin-bottom: 1.4rem;
    box-shadow: 0 10px 26px rgba(59, 130, 246, 0.14);
    border: 1px solid #93C5FD;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 1.5rem;
}

.hero-brand-pill {
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    background: #FFFFFF;
    border: 1px solid #93C5FD;
    border-radius: 999px;
    padding: 0.3rem 0.85rem;
    font-size: 0.78rem;
    font-weight: 600;
    color: #1E3A8A !important;
    margin-bottom: 0.7rem;
    letter-spacing: 0.02em;
}

div[data-testid="stMarkdownContainer"] .hero-card h1,
.hero-card h1 {
    color: #0F172A !important;
    font-size: 1.85rem !important;
    font-weight: 800 !important;
    margin: 0 0 0.45rem 0 !important;
    letter-spacing: -0.02em;
    line-height: 1.2 !important;
}

div[data-testid="stMarkdownContainer"] .hero-card p,
.hero-card p {
    color: #1E293B !important;
    font-size: 0.98rem !important;
    margin: 0 !important;
    line-height: 1.55 !important;
    max-width: 720px;
}

/* Progress Stepper Card */
.stepper-wrapper {
    background: linear-gradient(135deg, #FFFFFF 0%, #EFF6FF 100%);
    border: 1px solid #93C5FD;
    border-radius: 16px;
    padding: 1.15rem 1.5rem;
    margin-bottom: 1.25rem;
    box-shadow: 0 6px 20px rgba(59, 130, 246, 0.07);
}

.stepper-top-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 0.75rem;
    flex-wrap: wrap;
    gap: 0.5rem;
}

.stepper-count {
    font-size: 0.84rem;
    font-weight: 700;
    color: #1E3A8A !important;
    background: #DBEAFE;
    border: 1px solid #93C5FD;
    padding: 0.28rem 0.75rem;
    border-radius: 999px;
}

.stepper-percent {
    font-size: 0.84rem;
    font-weight: 600;
    color: #1E3A8A !important;
}

.progress-track {
    width: 100%;
    height: 8px;
    background: #DBEAFE;
    border-radius: 999px;
    overflow: hidden;
    margin-bottom: 1rem;
}

.progress-fill {
    height: 100%;
    background: linear-gradient(90deg, #93C5FD 0%, #60A5FA 100%);
    border-radius: 999px;
    transition: width 0.35s ease;
}

.stepper-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 0.75rem;
}

.step-pill {
    display: flex;
    align-items: center;
    gap: 0.65rem;
    padding: 0.6rem 0.85rem;
    border-radius: 10px;
    border: 1px solid #BFDBFE;
    background: #FFFFFF;
}

.step-pill.active {
    background: #DBEAFE;
    border-color: #60A5FA;
}

.step-pill.completed {
    background: #F0FDF4;
    border-color: #86EFAC;
}

.step-pill-num {
    width: 26px;
    height: 26px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 0.78rem;
    font-weight: 700;
    background: #EFF6FF;
    border: 1px solid #93C5FD;
    color: #1E3A8A !important;
    flex-shrink: 0;
}

.step-pill.active .step-pill-num {
    background: #60A5FA;
    border-color: #3B82F6;
    color: #0F172A !important;
}

.step-pill.completed .step-pill-num {
    background: #16A34A;
    border-color: #16A34A;
    color: #FFFFFF !important;
}

.step-pill-title {
    font-size: 0.84rem;
    font-weight: 600;
    color: #111827 !important;
}

/* Main Step Card Container */
@keyframes fadeSlideIn {
    from {
        opacity: 0;
        transform: translateY(6px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

div[data-testid="stVerticalBlockBorderWrapper"],
.step-header-box {
    animation: fadeSlideIn 0.25s ease-out;
}

.step-header-box {
    background: linear-gradient(135deg, #EFF6FF 0%, #DBEAFE 100%);
    border: 1px solid #93C5FD;
    border-left: 5px solid #60A5FA;
    border-radius: 14px;
    padding: 1.15rem 1.4rem;
    margin-bottom: 1.25rem;
    box-shadow: 0 4px 16px rgba(59, 130, 246, 0.07);
}

.step-header-title {
    font-size: 1.25rem;
    font-weight: 700;
    color: #0F172A !important;
    margin: 0 0 0.25rem 0;
}

.step-header-subtitle {
    font-size: 0.92rem;
    color: #334155 !important;
    margin: 0;
}

/* Styled Card Container using st.container(border=True) */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: linear-gradient(180deg, #FFFFFF 0%, #EFF6FF 100%) !important;
    border: 1px solid #93C5FD !important;
    border-radius: 16px !important;
    padding: 1.35rem 1.5rem 1.5rem 1.5rem !important;
    box-shadow: 0 10px 28px rgba(59, 130, 246, 0.08) !important;
}

/* Widget Labels & Hide Question Mark Tooltip Icons */
div[data-testid="stWidgetLabel"] label,
div[data-testid="stWidgetLabel"] p {
    color: #111827 !important;
    font-weight: 600 !important;
    font-size: 0.89rem !important;
    margin-bottom: 0.2rem !important;
}

div[data-testid="stTooltipIcon"] {
    display: none !important;
}

/* Select Box Design: Completely Transparent Background, 1px Black Border, Black Text & Icons */
div[data-testid="stSelectbox"],
div[data-testid="stSelectbox"] > div,
div[data-testid="stSelectbox"] > div > div,
div[data-testid="stSelectbox"] div[data-baseweb="select"],
div[data-testid="stSelectbox"] div[data-baseweb="select"] > div,
div[data-testid="stSelectbox"] div[data-baseweb="select"] > div:hover,
div[data-testid="stSelectbox"] div[data-baseweb="select"] > div:focus,
div[data-testid="stSelectbox"] div[data-baseweb="select"] > div:focus-within,
div[data-testid="stSelectbox"] div[data-baseweb="select"] > div:active,
div[data-testid="stSelectbox"] div[data-baseweb="select"] > div[aria-expanded="true"],
div[data-testid="stSelectbox"] div[data-baseweb="select"] > div[aria-selected="true"] {
    background-color: transparent !important;
    background: transparent !important;
    box-shadow: none !important;
}

div[data-testid="stSelectbox"] div[data-baseweb="select"] > div,
div[data-testid="stSelectbox"] div[data-baseweb="select"] > div:hover,
div[data-testid="stSelectbox"] div[data-baseweb="select"] > div:focus,
div[data-testid="stSelectbox"] div[data-baseweb="select"] > div:focus-within,
div[data-testid="stSelectbox"] div[data-baseweb="select"] > div:active,
div[data-testid="stSelectbox"] div[data-baseweb="select"] > div[aria-expanded="true"],
div[data-testid="stSelectbox"] div[data-baseweb="select"] > div[aria-selected="true"] {
    border: 1px solid #000000 !important;
    border-radius: 10px !important;
    min-height: 44px !important;
    color: #000000 !important;
    transition: none !important;
}

div[data-testid="stSelectbox"] div[data-baseweb="select"] > div *,
div[data-testid="stSelectbox"] div[data-baseweb="select"] > div *:hover,
div[data-testid="stSelectbox"] div[data-baseweb="select"] > div *:focus,
div[data-testid="stSelectbox"] div[data-baseweb="select"] > div *:active {
    background-color: transparent !important;
    background: transparent !important;
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    font-size: 0.93rem !important;
}

div[data-testid="stSelectbox"] div[data-baseweb="select"] input::placeholder,
div[data-testid="stSelectbox"] div[data-baseweb="select"] input:hover::placeholder,
div[data-testid="stSelectbox"] div[data-baseweb="select"] input:focus::placeholder,
div[data-testid="stSelectbox"] div[data-baseweb="select"] input:active::placeholder {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    opacity: 1 !important;
}

div[data-testid="stSelectbox"] div[data-baseweb="select"] input::-webkit-input-placeholder,
div[data-testid="stSelectbox"] div[data-baseweb="select"] input:hover::-webkit-input-placeholder,
div[data-testid="stSelectbox"] div[data-baseweb="select"] input:focus::-webkit-input-placeholder,
div[data-testid="stSelectbox"] div[data-baseweb="select"] input:active::-webkit-input-placeholder {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    opacity: 1 !important;
}

div[data-testid="stSelectbox"] div[data-baseweb="select"] svg,
div[data-testid="stSelectbox"] div[data-baseweb="select"] svg * {
    fill: #000000 !important;
    color: #000000 !important;
}

/* Make only the selectbox dropdown arrows smaller */
div[data-testid="stSelectbox"] div[data-baseweb="select"] svg,
div[data-testid="stMultiSelect"] div[data-baseweb="select"] svg {
    width: 12px !important;
    height: 12px !important;
    min-width: 12px !important;
    max-width: 12px !important;
    flex: 0 0 12px !important;
}

/* Dropdown Popover Menu: White Background with Black Border */
div[data-baseweb="popover"],
div[data-baseweb="popover"] > div,
div[data-baseweb="popover"] ul,
ul[data-baseweb="menu"] {
    background-color: #FFFFFF !important;
    color: #000000 !important;
}

div[data-baseweb="popover"] {
    border: 1.5px solid #000000 !important;
    border-radius: 10px !important;
    box-shadow: 0 12px 30px rgba(15, 23, 42, 0.16) !important;
    overflow: hidden !important;
}

ul[data-baseweb="menu"] li {
    background-color: #FFFFFF !important;
    color: #000000 !important;
    font-size: 0.92rem !important;
}

ul[data-baseweb="menu"] li * {
    color: #000000 !important;
    background-color: transparent !important;
}

ul[data-baseweb="menu"] li:hover,
ul[data-baseweb="menu"] li[aria-selected="true"] {
    background-color: #DBEAFE !important;
    color: #1E3A8A !important;
}

ul[data-baseweb="menu"] li:hover *,
ul[data-baseweb="menu"] li[aria-selected="true"] * {
    color: #1E3A8A !important;
}

/* Numerical Input Design: Completely Transparent Box, 1px Black Border, Black Text & +/- Controls */
div[data-testid="stNumberInput"],
div[data-testid="stNumberInput"] > div,
div[data-testid="stNumberInput"] > div > div,
div[data-testid="stNumberInput"] > div:hover,
div[data-testid="stNumberInput"] > div:focus,
div[data-testid="stNumberInput"] > div:focus-within,
div[data-testid="stNumberInput"] > div:active,
div[data-testid="stNumberInput"] div[data-baseweb="base-input"],
div[data-testid="stNumberInput"] div[data-baseweb="base-input"]:hover,
div[data-testid="stNumberInput"] div[data-baseweb="base-input"]:focus-within,
div[data-testid="stNumberInput"] div[data-baseweb="input"],
div[data-testid="stNumberInput"] div[data-baseweb="input"]:hover,
div[data-testid="stNumberInput"] div[data-baseweb="input"]:focus-within,
div[data-testid="stNumberInput"] input,
div[data-testid="stNumberInput"] input:hover,
div[data-testid="stNumberInput"] input:focus,
div[data-testid="stNumberInput"] input:active {
    background-color: transparent !important;
    background: transparent !important;
    box-shadow: none !important;
}

div[data-testid="stNumberInput"] > div,
div[data-testid="stNumberInput"] > div:hover,
div[data-testid="stNumberInput"] > div:focus,
div[data-testid="stNumberInput"] > div:focus-within,
div[data-testid="stNumberInput"] > div:active {
    border: 1px solid #000000 !important;
    border-radius: 10px !important;
    min-height: 44px !important;
    overflow: hidden !important;
    transition: none !important;
}

div[data-testid="stNumberInput"] div[data-baseweb="base-input"],
div[data-testid="stNumberInput"] div[data-baseweb="input"] {
    border: none !important;
}

/* User-entered text & numerical values (normal, hover, focus, active) */
input,
input:hover,
input:focus,
input:active,
textarea,
textarea:hover,
textarea:focus,
textarea:active,
div[data-testid="stNumberInput"] input,
div[data-testid="stNumberInput"] input:hover,
div[data-testid="stNumberInput"] input:focus,
div[data-testid="stNumberInput"] input:active,
div[data-testid="stTextInput"] input,
div[data-testid="stTextInput"] input:hover,
div[data-testid="stTextInput"] input:focus,
div[data-testid="stTextInput"] input:active,
div[data-testid="stTextArea"] textarea,
div[data-testid="stTextArea"] textarea:hover,
div[data-testid="stTextArea"] textarea:focus,
div[data-testid="stTextArea"] textarea:active,
div[data-baseweb="base-input"] input,
div[data-baseweb="base-input"] input:hover,
div[data-baseweb="base-input"] input:focus,
div[data-baseweb="base-input"] input:active,
div[data-baseweb="base-input"] textarea,
div[data-baseweb="base-input"] textarea:hover,
div[data-baseweb="base-input"] textarea:focus,
div[data-baseweb="base-input"] textarea:active,
div[data-baseweb="input"] input,
div[data-baseweb="input"] input:hover,
div[data-baseweb="input"] input:focus,
div[data-baseweb="input"] input:active,
div[data-baseweb="textarea"] textarea,
div[data-baseweb="textarea"] textarea:hover,
div[data-baseweb="textarea"] textarea:focus,
div[data-baseweb="textarea"] textarea:active {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    caret-color: #000000 !important;
}

div[data-testid="stNumberInput"] input,
div[data-testid="stTextInput"] input,
div[data-testid="stTextArea"] textarea,
div[data-baseweb="base-input"] input,
div[data-baseweb="base-input"] textarea,
div[data-baseweb="input"] input,
div[data-baseweb="textarea"] textarea {
    opacity: 1 !important;
    font-weight: 600 !important;
    font-size: 0.95rem !important;
}

/* Placeholder text (normal, hover, focus, active) */
input::placeholder,
input:hover::placeholder,
input:focus::placeholder,
input:active::placeholder,
textarea::placeholder,
textarea:hover::placeholder,
textarea:focus::placeholder,
textarea:active::placeholder,
div[data-testid="stNumberInput"] input::placeholder,
div[data-testid="stNumberInput"] input:hover::placeholder,
div[data-testid="stNumberInput"] input:focus::placeholder,
div[data-testid="stNumberInput"] input:active::placeholder,
div[data-testid="stTextInput"] input::placeholder,
div[data-testid="stTextInput"] input:hover::placeholder,
div[data-testid="stTextInput"] input:focus::placeholder,
div[data-testid="stTextInput"] input:active::placeholder,
div[data-testid="stTextArea"] textarea::placeholder,
div[data-testid="stTextArea"] textarea:hover::placeholder,
div[data-testid="stTextArea"] textarea:focus::placeholder,
div[data-testid="stTextArea"] textarea:active::placeholder,
div[data-baseweb="base-input"] input::placeholder,
div[data-baseweb="base-input"] input:hover::placeholder,
div[data-baseweb="base-input"] input:focus::placeholder,
div[data-baseweb="base-input"] input:active::placeholder,
div[data-baseweb="base-input"] textarea::placeholder,
div[data-baseweb="base-input"] textarea:hover::placeholder,
div[data-baseweb="base-input"] textarea:focus::placeholder,
div[data-baseweb="base-input"] textarea:active::placeholder,
div[data-baseweb="input"] input::placeholder,
div[data-baseweb="input"] input:hover::placeholder,
div[data-baseweb="input"] input:focus::placeholder,
div[data-baseweb="input"] input:active::placeholder,
div[data-baseweb="textarea"] textarea::placeholder,
div[data-baseweb="textarea"] textarea:hover::placeholder,
div[data-baseweb="textarea"] textarea:focus::placeholder,
div[data-baseweb="textarea"] textarea:active::placeholder {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    opacity: 1 !important;
}

input::-webkit-input-placeholder,
input:hover::-webkit-input-placeholder,
input:focus::-webkit-input-placeholder,
input:active::-webkit-input-placeholder,
textarea::-webkit-input-placeholder,
textarea:hover::-webkit-input-placeholder,
textarea:focus::-webkit-input-placeholder,
textarea:active::-webkit-input-placeholder,
div[data-testid="stNumberInput"] input::-webkit-input-placeholder,
div[data-testid="stNumberInput"] input:hover::-webkit-input-placeholder,
div[data-testid="stNumberInput"] input:focus::-webkit-input-placeholder,
div[data-testid="stNumberInput"] input:active::-webkit-input-placeholder,
div[data-testid="stTextInput"] input::-webkit-input-placeholder,
div[data-testid="stTextInput"] input:hover::-webkit-input-placeholder,
div[data-testid="stTextInput"] input:focus::-webkit-input-placeholder,
div[data-testid="stTextInput"] input:active::-webkit-input-placeholder,
div[data-testid="stTextArea"] textarea::-webkit-input-placeholder,
div[data-testid="stTextArea"] textarea:hover::-webkit-input-placeholder,
div[data-testid="stTextArea"] textarea:focus::-webkit-input-placeholder,
div[data-testid="stTextArea"] textarea:active::-webkit-input-placeholder,
div[data-baseweb="base-input"] input::-webkit-input-placeholder,
div[data-baseweb="base-input"] input:hover::-webkit-input-placeholder,
div[data-baseweb="base-input"] input:focus::-webkit-input-placeholder,
div[data-baseweb="base-input"] input:active::-webkit-input-placeholder,
div[data-baseweb="base-input"] textarea::-webkit-input-placeholder,
div[data-baseweb="base-input"] textarea:hover::-webkit-input-placeholder,
div[data-baseweb="base-input"] textarea:focus::-webkit-input-placeholder,
div[data-baseweb="base-input"] textarea:active::-webkit-input-placeholder,
div[data-baseweb="input"] input::-webkit-input-placeholder,
div[data-baseweb="input"] input:hover::-webkit-input-placeholder,
div[data-baseweb="input"] input:focus::-webkit-input-placeholder,
div[data-baseweb="input"] input:active::-webkit-input-placeholder,
div[data-baseweb="textarea"] textarea::-webkit-input-placeholder,
div[data-baseweb="textarea"] textarea:hover::-webkit-input-placeholder,
div[data-baseweb="textarea"] textarea:focus::-webkit-input-placeholder,
div[data-baseweb="textarea"] textarea:active::-webkit-input-placeholder {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    opacity: 1 !important;
}

div[data-testid="stNumberInput"] button,
div[data-testid="stNumberInput"] button:hover,
div[data-testid="stNumberInput"] button:focus,
div[data-testid="stNumberInput"] button:active {
    background-color: transparent !important;
    background: transparent !important;
    color: #000000 !important;
    border-left: 1px solid #000000 !important;
    min-width: 36px !important;
    box-shadow: none !important;
}

div[data-testid="stNumberInput"] button:disabled {
    opacity: 0.45 !important;
    color: #000000 !important;
}

div[data-testid="stNumberInput"] button svg:not([fill="none"]),
div[data-testid="stNumberInput"] button svg:not([fill="none"]) * {
    fill: #000000 !important;
    color: #000000 !important;
}

div[data-testid="stNumberInput"] button svg[fill="none"],
div[data-testid="stNumberInput"] button svg[fill="none"] * {
    stroke: #000000 !important;
    color: #000000 !important;
}

/* Primary & Secondary Buttons (Light Blue Primary) */
div.stButton > button[kind="primary"],
button[data-testid="baseButton-primary"],
button[data-testid="stBaseButton-primary"] {
    background: linear-gradient(135deg, #93C5FD 0%, #60A5FA 100%) !important;
    color: #0F172A !important;
    border: 1px solid #3B82F6 !important;
    border-radius: 10px !important;
    min-height: 46px !important;
    padding: 0.65rem 1.4rem !important;
    font-weight: 700 !important;
    font-size: 0.95rem !important;
    box-shadow: 0 4px 14px rgba(96, 165, 250, 0.28) !important;
    transition: transform 0.15s ease, box-shadow 0.2s ease !important;
}

div.stButton > button[kind="primary"] *,
button[data-testid="baseButton-primary"] *,
button[data-testid="stBaseButton-primary"] * {
    color: #0F172A !important;
}

div.stButton > button[kind="primary"]:hover,
button[data-testid="baseButton-primary"]:hover,
button[data-testid="stBaseButton-primary"]:hover {
    background: linear-gradient(135deg, #60A5FA 0%, #3B82F6 100%) !important;
    box-shadow: 0 6px 18px rgba(59, 130, 246, 0.34) !important;
    transform: translateY(-1px);
}

div.stButton > button[kind="secondary"],
button[data-testid="baseButton-secondary"],
button[data-testid="stBaseButton-secondary"] {
    background: #FFFFFF !important;
    color: #111827 !important;
    border: 1px solid #93C5FD !important;
    border-radius: 10px !important;
    min-height: 46px !important;
    padding: 0.65rem 1.4rem !important;
    font-weight: 600 !important;
    font-size: 0.95rem !important;
    transition: all 0.15s ease !important;
}

div.stButton > button[kind="secondary"] *,
button[data-testid="baseButton-secondary"] *,
button[data-testid="stBaseButton-secondary"] * {
    color: #111827 !important;
}

div.stButton > button[kind="secondary"]:hover,
button[data-testid="baseButton-secondary"]:hover,
button[data-testid="stBaseButton-secondary"]:hover {
    background: #DBEAFE !important;
    border-color: #60A5FA !important;
    color: #1E3A8A !important;
}

div.stButton > button[kind="secondary"]:hover *,
button[data-testid="baseButton-secondary"]:hover *,
button[data-testid="stBaseButton-secondary"]:hover * {
    color: #1E3A8A !important;
}

/* Validation Alert Box */
.validation-box {
    background: #FEF2F2;
    border: 1px solid #FCA5A5;
    border-left: 5px solid #DC2626;
    border-radius: 12px;
    padding: 0.95rem 1.2rem;
    margin-bottom: 1.15rem;
}

.validation-box-title {
    font-size: 0.92rem;
    font-weight: 700;
    color: #991B1B !important;
    margin: 0 0 0.3rem 0;
}

.validation-box-text {
    font-size: 0.87rem;
    color: #7F1D1D !important;
    margin: 0;
    line-height: 1.5;
}

/* Results Cards */
.result-card {
    background: linear-gradient(135deg, #FFFFFF 0%, #EFF6FF 100%);
    border: 1px solid #93C5FD;
    border-radius: 16px;
    padding: 1.6rem 1.75rem;
    box-shadow: 0 8px 24px rgba(30, 64, 175, 0.08);
    height: 100%;
}

.result-card-label {
    font-size: 0.85rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: #1E3A8A !important;
    margin-bottom: 0.5rem;
}

.result-score-value {
    font-size: 2.5rem;
    font-weight: 800;
    color: #1D4ED8 !important;
    line-height: 1.1;
    margin-bottom: 0.75rem;
}

.result-score-sub {
    font-size: 0.9rem;
    color: #475569 !important;
    margin-bottom: 0.85rem;
}

.score-bar-track {
    width: 100%;
    height: 10px;
    background: #DBEAFE;
    border-radius: 999px;
    overflow: hidden;
}

.score-bar-fill {
    height: 100%;
    background: linear-gradient(90deg, #93C5FD 0%, #60A5FA 100%);
    border-radius: 999px;
}

.status-card-pass {
    background: linear-gradient(135deg, #F0FDF4 0%, #DCFCE7 100%);
    border: 1px solid #86EFAC;
    border-left: 6px solid #16A34A;
    border-radius: 16px;
    padding: 1.6rem 1.75rem;
    box-shadow: 0 8px 24px rgba(22, 163, 74, 0.08);
    height: 100%;
}

.status-card-fail {
    background: linear-gradient(135deg, #FEF2F2 0%, #FEE2E2 100%);
    border: 1px solid #FCA5A5;
    border-left: 6px solid #DC2626;
    border-radius: 16px;
    padding: 1.6rem 1.75rem;
    box-shadow: 0 8px 24px rgba(220, 38, 38, 0.08);
    height: 100%;
}

.status-badge-pass {
    display: inline-block;
    background: #16A34A;
    color: #FFFFFF !important;
    font-size: 1.25rem;
    font-weight: 800;
    padding: 0.45rem 1.15rem;
    border-radius: 10px;
    margin: 0.35rem 0 0.75rem 0;
    letter-spacing: 0.03em;
}

.status-badge-fail {
    display: inline-block;
    background: #DC2626;
    color: #FFFFFF !important;
    font-size: 1.25rem;
    font-weight: 800;
    padding: 0.45rem 1.15rem;
    border-radius: 10px;
    margin: 0.35rem 0 0.75rem 0;
    letter-spacing: 0.03em;
}

.status-desc {
    font-size: 0.92rem;
    color: #1F2937 !important;
    line-height: 1.5;
    margin: 0;
}

.summary-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 0.9rem;
    margin-top: 1.25rem;
}

.summary-mini-card {
    background: #EFF6FF;
    border: 1px solid #93C5FD;
    border-radius: 12px;
    padding: 0.9rem 1rem;
}

.summary-mini-label {
    font-size: 0.78rem;
    font-weight: 600;
    color: #1E3A8A !important;
    margin-bottom: 0.25rem;
}

.summary-mini-val {
    font-size: 1.1rem;
    font-weight: 700;
    color: #0F172A !important;
}

.info-banner {
    background: #DBEAFE;
    border: 1px solid #93C5FD;
    border-radius: 12px;
    padding: 0.95rem 1.2rem;
    margin-top: 1.25rem;
    font-size: 0.88rem;
    color: #1E3A8A !important;
}

/* Footer */
.app-footer {
    margin-top: 2.5rem;
    padding-top: 1.1rem;
    border-top: 1px solid #93C5FD;
    text-align: center;
    font-size: 0.84rem;
    color: #334155 !important;
}

@media (max-width: 768px) {
    .stepper-grid,
    .summary-grid {
        grid-template-columns: 1fr;
    }
    .hero-card {
        padding: 1.4rem 1.3rem;
    }
}

/* Final override: recolor only icon graphics in the existing Streamlit header */
[data-testid="stHeader"] svg,
[data-testid="stHeader"] svg *,
[data-testid="stToolbar"] svg,
[data-testid="stToolbar"] svg *,
[data-testid="stHeaderActionElements"] svg,
[data-testid="stHeaderActionElements"] svg *,
header[data-testid="stHeader"] svg,
header[data-testid="stHeader"] svg * {
    color: #000000 !important;
    stroke: #000000 !important;
    fill: #000000 !important;
    filter: brightness(0) !important;
}

/* Material/icon-font glyphs in the existing header */
[data-testid="stHeader"] [data-testid="stIconMaterial"],
[data-testid="stHeader"] [data-testid="stIconMaterial"] *,
[data-testid="stToolbar"] [data-testid="stIconMaterial"] {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
}
</style>
""",
    unsafe_allow_html=True,
)

# --------------------------------
# 4. Load Saved Models and Data
# --------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


@st.cache_resource
def load_models():
    regression_model = joblib.load(
        os.path.join(BASE_DIR, "regression_model.pkl")
    )
    classification_model = joblib.load(
        os.path.join(BASE_DIR, "classification_model.pkl")
    )
    columns = joblib.load(
        os.path.join(BASE_DIR, "feature_columns.pkl")
    )
    return regression_model, classification_model, columns


@st.cache_data
def load_dataset():
    return pd.read_csv(
        os.path.join(BASE_DIR, "student-mat.csv"),
        sep=";",
    )


reg_model, class_model, feature_columns = load_models()
data = load_dataset()
input_columns = [col for col in data.columns if col != "G3"]

# --------------------------------
# 5. Helper & Prediction Functions
# --------------------------------


def format_option(column, value):
    mapping = OPTION_LABELS.get(column, {})
    if value in mapping:
        return mapping[value]
    return str(value).replace("_", " ").title()


def is_dropdown_column(column):
    return data[column].dtype == "object" or column in DROPDOWN_NUMERIC_COLUMNS


def get_numeric_bounds(column):
    minimum = 0
    maximum = max(0, int(data[column].max()))
    default = 0
    return minimum, maximum, default


def init_session_state():
    if "current_step" not in st.session_state:
        st.session_state.current_step = 1
    if "form_data" not in st.session_state:
        st.session_state.form_data = {}
    if "show_results" not in st.session_state:
        st.session_state.show_results = False
    if "prediction_result" not in st.session_state:
        st.session_state.prediction_result = None
    if "validation_errors" not in st.session_state:
        st.session_state.validation_errors = []

    # Pre-populate numeric defaults so all steps remain valid and editable
    for col in input_columns:
        if not is_dropdown_column(col) and col not in st.session_state.form_data:
            _, _, default = get_numeric_bounds(col)
            st.session_state.form_data[col] = default


def reset_application():
    st.session_state.current_step = 1
    st.session_state.form_data = {}
    st.session_state.show_results = False
    st.session_state.prediction_result = None
    st.session_state.validation_errors = []
    for key in list(st.session_state.keys()):
        if key.startswith("widget_"):
            del st.session_state[key]
    init_session_state()


def validate_columns(columns):
    missing_fields = []
    for col in columns:
        val = st.session_state.form_data.get(col)
        if val is None or val == "":
            missing_fields.append(FIELD_LABELS.get(col, col))
        elif not is_dropdown_column(col):
            minimum, maximum, _ = get_numeric_bounds(col)
            if val < minimum or val > maximum:
                missing_fields.append(
                    f"{FIELD_LABELS.get(col, col)} (must be between {minimum} and {maximum})"
                )
    return missing_fields


def predict_student(input_values):
    input_data = dict(zip(input_columns, input_values))

    student = pd.DataFrame([input_data])

    # Convert categorical data into numerical data
    student = pd.get_dummies(
        student,
        drop_first=True,
        dtype=int,
    )

    # Match training columns
    student = student.reindex(
        columns=feature_columns,
        fill_value=0,
    )

    # Regression prediction
    marks = reg_model.predict(student)[0]

    # Classification prediction
    result = class_model.predict(student)[0]

    status = "PASS" if result == 1 else "FAIL"

    return float(marks), status


def render_field_input(column):
    label = FIELD_LABELS.get(column, column)

    if is_dropdown_column(column):
        raw_options = data[column].dropna().unique().tolist()
        if column in DROPDOWN_NUMERIC_COLUMNS:
            options = sorted(int(x) for x in raw_options)
        else:
            options = sorted(raw_options)

        saved_val = st.session_state.form_data.get(column)
        default_index = options.index(saved_val) if saved_val in options else None

        value = st.selectbox(
            label=label,
            options=options,
            index=default_index,
            placeholder=FIELD_PLACEHOLDERS.get(column, f"Select {label}"),
            format_func=lambda val, col=column: format_option(col, val),
            key=f"widget_{column}",
        )
        st.session_state.form_data[column] = value
    else:
        minimum, maximum, default = get_numeric_bounds(column)
        saved_val = st.session_state.form_data.get(column, default)
        if saved_val is None:
            saved_val = default
        current_val = max(minimum, min(maximum, int(saved_val)))

        if minimum < maximum:
            value = st.number_input(
                label=label,
                min_value=minimum,
                max_value=maximum,
                value=current_val,
                step=1,
                key=f"widget_{column}",
            )
        else:
            value = st.number_input(
                label=label,
                value=current_val,
                step=1,
                key=f"widget_{column}",
            )
        st.session_state.form_data[column] = int(value)


init_session_state()

# --------------------------------
# 6. Sidebar Navigation & Guide
# --------------------------------

with st.sidebar:
    st.markdown(
        """
<div class="sidebar-brand">
    <div class="sidebar-logo-icon">🎓</div>
    <div class="sidebar-brand-text">
        <h2>EduMetric</h2>
        <span>Academic Analytics</span>
    </div>
</div>
""",
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="sidebar-section-title">Assessment Progress</div>',
        unsafe_allow_html=True,
    )

    for step in STEPS:
        step_num = step["number"]
        if st.session_state.show_results or step_num < st.session_state.current_step:
            state_class = "completed"
            badge_text = "✓"
            sub_text = "Completed"
        elif step_num == st.session_state.current_step:
            state_class = "active"
            badge_text = str(step_num)
            sub_text = "In Progress"
        else:
            state_class = ""
            badge_text = str(step_num)
            sub_text = "Upcoming"

        st.markdown(
            f"""
<div class="sidebar-step-item {state_class}">
    <div class="sidebar-step-badge">{badge_text}</div>
    <div>
        <div class="sidebar-step-label">Step {step_num}: {step['short_title']}</div>
        <div class="sidebar-step-sub">{sub_text}</div>
    </div>
</div>
""",
            unsafe_allow_html=True,
        )

    st.markdown(
        """
<div class="sidebar-info-card">
    <p><strong>How EduMetric Works</strong><br>
    Complete all three steps with student background, academic records, and lifestyle details to receive an estimated final examination score and pass/fail status.</p>
</div>
""",
        unsafe_allow_html=True,
    )

    st.markdown("<div style='height: 0.75rem;'></div>", unsafe_allow_html=True)

    if st.button("Reset Assessment", type="secondary", use_container_width=True):
        reset_application()
        st.rerun()

# --------------------------------
# 7. Top Hero Header
# --------------------------------

st.markdown(
    """
<div class="hero-card">
    <div>
        <div class="hero-brand-pill">🎓 EduMetric • Academic Performance Platform</div>
        <h1>Student Performance Prediction System</h1>
        <p>A structured three-step assessment to estimate final examination marks and overall academic standing from student, family, academic, and lifestyle profiles.</p>
    </div>
</div>
""",
    unsafe_allow_html=True,
)

# --------------------------------
# 8. Results View or Multi-Step Form
# --------------------------------

if st.session_state.show_results and st.session_state.prediction_result is not None:
    res = st.session_state.prediction_result
    marks = res["marks"]
    status = res["status"]
    score_pct = max(0.0, min(100.0, (marks / 20.0) * 100.0))

    st.markdown(
        """
<div class="step-header-box">
    <div class="step-header-title">📊 Student Performance Results</div>
    <p class="step-header-subtitle">Estimated academic outcome based on the complete three-step student assessment.</p>
</div>
""",
        unsafe_allow_html=True,
    )

    res_col1, res_col2 = st.columns(2, gap="large")

    with res_col1:
        st.markdown(
            f"""
<div class="result-card">
    <div class="result-card-label">Predicted Final Marks</div>
    <div class="result-score-value">{marks:.2f} / 20</div>
    <div class="result-score-sub">Estimated Final Examination Score ({score_pct:.1f}%)</div>
    <div class="score-bar-track">
        <div class="score-bar-fill" style="width: {score_pct:.1f}%;"></div>
    </div>
</div>
""",
            unsafe_allow_html=True,
        )

    with res_col2:
        if status == "PASS":
            st.markdown(
                """
<div class="status-card-pass">
    <div class="result-card-label">Student Result</div>
    <div class="status-badge-pass">PASS</div>
    <p class="status-desc">The student is projected to meet the passing academic standard for the final examination.</p>
</div>
""",
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                """
<div class="status-card-fail">
    <div class="result-card-label">Student Result</div>
    <div class="status-badge-fail">FAIL</div>
    <p class="status-desc">The student may require additional academic support to achieve the passing standard.</p>
</div>
""",
                unsafe_allow_html=True,
            )

    g1_val = st.session_state.form_data.get("G1", 0)
    g2_val = st.session_state.form_data.get("G2", 0)
    absences_val = st.session_state.form_data.get("absences", 0)
    failures_val = st.session_state.form_data.get("failures", 0)

    st.markdown(
        f"""
<div class="summary-grid">
    <div class="summary-mini-card">
        <div class="summary-mini-label">First Period Examination Marks</div>
        <div class="summary-mini-val">{g1_val} / 20</div>
    </div>
    <div class="summary-mini-card">
        <div class="summary-mini-label">Second Period Examination Marks</div>
        <div class="summary-mini-val">{g2_val} / 20</div>
    </div>
    <div class="summary-mini-card">
        <div class="summary-mini-label">School Absences</div>
        <div class="summary-mini-val">{absences_val}</div>
    </div>
    <div class="summary-mini-card">
        <div class="summary-mini-label">Previous Class Failures</div>
        <div class="summary-mini-val">{failures_val}</div>
    </div>
</div>
<div class="info-banner">
    <strong>Note:</strong> These results provide an estimated academic outlook based on the student information submitted across all three steps.
</div>
""",
        unsafe_allow_html=True,
    )

    st.markdown("<div style='height: 1.25rem;'></div>", unsafe_allow_html=True)

    action_col1, action_col2, _ = st.columns([1.2, 1.2, 2])
    with action_col1:
        if st.button("← Edit Student Details", type="secondary", use_container_width=True):
            st.session_state.show_results = False
            st.rerun()
    with action_col2:
        if st.button("Start New Prediction", type="primary", use_container_width=True):
            reset_application()
            st.rerun()

else:
    current_step = st.session_state.current_step
    active_step_meta = STEPS[current_step - 1]
    progress_pct = int((current_step / 3) * 100)

    # Progress Indicator Banner
    pills_html = []
    for step in STEPS:
        s_num = step["number"]
        if s_num < current_step:
            cls = "completed"
            icon_txt = "✓"
        elif s_num == current_step:
            cls = "active"
            icon_txt = str(s_num)
        else:
            cls = ""
            icon_txt = str(s_num)
        pills_html.append(
            f'<div class="step-pill {cls}">'
            f'<div class="step-pill-num">{icon_txt}</div>'
            f'<div class="step-pill-title">{step["short_title"]}</div>'
            f'</div>'
        )

    st.markdown(
        f"""
<div class="stepper-wrapper">
    <div class="stepper-top-row">
        <span class="stepper-count">Step {current_step} of 3</span>
        <span class="stepper-percent">{progress_pct}% Complete</span>
    </div>
    <div class="progress-track">
        <div class="progress-fill" style="width: {progress_pct}%;"></div>
    </div>
    <div class="stepper-grid">
        {"".join(pills_html)}
    </div>
</div>
""",
        unsafe_allow_html=True,
    )

    # Active Step Header
    st.markdown(
        f"""
<div class="step-header-box">
    <div class="step-header-title">{active_step_meta['icon']} Step {current_step}: {active_step_meta['title']}</div>
    <p class="step-header-subtitle">{active_step_meta['subtitle']}</p>
</div>
""",
        unsafe_allow_html=True,
    )

    # Validation Messages (if any)
    if st.session_state.validation_errors:
        missing_str = ", ".join(st.session_state.validation_errors)
        st.markdown(
            f"""
<div class="validation-box">
    <div class="validation-box-title">Please complete all required fields before continuing</div>
    <p class="validation-box-text">Missing or invalid fields: {missing_str}</p>
</div>
""",
            unsafe_allow_html=True,
        )

    # Active Step Form Card (Only current step is rendered)
    with st.container(border=True):
        step_columns = active_step_meta["columns"]
        grid_cols = st.columns(3, gap="medium")

        for idx, column in enumerate(step_columns):
            with grid_cols[idx % 3]:
                render_field_input(column)

        st.markdown("<div style='height: 1rem;'></div>", unsafe_allow_html=True)

        # Navigation Controls
        if current_step == 1:
            _, spacer_mid, nav_right = st.columns([1, 2, 1])
            with nav_right:
                if st.button("Next →", type="primary", use_container_width=True):
                    errors = validate_columns(step_columns)
                    if errors:
                        st.session_state.validation_errors = errors
                    else:
                        st.session_state.validation_errors = []
                        st.session_state.current_step = 2
                    st.rerun()

        elif current_step == 2:
            nav_left, spacer_mid, nav_right = st.columns([1, 2, 1])
            with nav_left:
                if st.button("← Previous", type="secondary", use_container_width=True):
                    st.session_state.validation_errors = []
                    st.session_state.current_step = 1
                    st.rerun()
            with nav_right:
                if st.button("Next →", type="primary", use_container_width=True):
                    errors = validate_columns(step_columns)
                    if errors:
                        st.session_state.validation_errors = errors
                    else:
                        st.session_state.validation_errors = []
                        st.session_state.current_step = 3
                    st.rerun()

        elif current_step == 3:
            nav_left, spacer_mid, nav_right = st.columns([1, 1.6, 1.4])
            with nav_left:
                if st.button("← Previous", type="secondary", use_container_width=True):
                    st.session_state.validation_errors = []
                    st.session_state.current_step = 2
                    st.rerun()
            with nav_right:
                if st.button("Predict Performance", type="primary", use_container_width=True):
                    all_errors = validate_columns(input_columns)
                    if all_errors:
                        st.session_state.validation_errors = all_errors
                        st.rerun()
                    else:
                        try:
                            ordered_values = [
                                st.session_state.form_data[col]
                                for col in input_columns
                            ]
                            marks, status = predict_student(ordered_values)
                            st.session_state.validation_errors = []
                            st.session_state.prediction_result = {
                                "marks": marks,
                                "status": status,
                            }
                            st.session_state.show_results = True
                            st.rerun()
                        except Exception as exc:
                            st.error(f"Unable to generate prediction: {exc}")

# --------------------------------
# 9. Clean Footer
# --------------------------------

st.markdown(
    """
<div class="app-footer">
    EduMetric • Student Academic Performance Prediction System
</div>
""",
    unsafe_allow_html=True,
)
