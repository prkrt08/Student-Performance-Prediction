# EduMetric — Student Performance Prediction

EduMetric is a Machine Learning web application that predicts a student's final academic marks and result (PASS/FAIL) based on student, family, academic, and lifestyle information.

The application uses Machine Learning algorithms to analyze student data and estimate academic performance through an interactive Streamlit web interface.

## Features

- Predicts estimated final examination marks out of 20.
- Predicts whether a student will PASS or FAIL.
- Interactive and user-friendly Streamlit interface.
- Accepts student, family, academic, and lifestyle information.
- Uses trained Machine Learning models for predictions.
- Deployed online using Streamlit Community Cloud.

## Technologies Used

- **Python** – Programming language.
- **Pandas** – Data manipulation and analysis.
- **NumPy** – Numerical operations.
- **Scikit-learn** – Machine Learning model development.
- **Matplotlib and Seaborn** – Data visualization.
- **Joblib** – Saving and loading trained models.
- **Streamlit** – Web application development.
- **GitHub** – Version control and project hosting.
- **Streamlit Community Cloud** – Application deployment.

## Machine Learning Algorithms

This project uses two supervised Machine Learning algorithms:

### 1. Linear Regression
Used to predict the student's estimated final examination marks (G3).

### 2. Random Forest Classifier
Used to classify students into two categories:

- PASS – Final marks greater than or equal to 10.
- FAIL – Final marks below 10.

## Dataset Information

The project uses the Student Performance Dataset.

The dataset contains information about:

- Student details
- Family background
- Parents' education and occupation
- Study time and past failures
- School and family support
- Lifestyle and personal activities
- Previous examination marks (G1 and G2)
- Student absences
- Final examination marks (G3)

**Target Variable:** G3 (Final Grade)

## Model Performance

The models were evaluated using a held-out test dataset.

### Classification Model

| Evaluation Metric | Score |
|---|---:|
| Accuracy | 92.31% |
| Precision | 95.18% |
| Recall | 95.76% |
| F1-Score | 95.47% |

### Regression Model

| Evaluation Metric | Score |
|---|---:|
| Mean Absolute Error (MAE) | 0.89 |
| R² Score | 0.8178 |

The regression model has an average prediction error of approximately 0.89 marks on the test set.

## Project Structure

```text
Student-Performance-Prediction/
│
├── app.py
├── student-mat.csv
├── regression_model.pkl
├── classification_model.pkl
├── feature_columns.pkl
├── requirements.txt
└── README.md
```

## Installation and Execution

Follow these steps to run the project locally.

**Step 1: Clone the repository**

```bash
git clone https://github.com/prkrt08/Student-Performance-Prediction.git
```

**Step 2: Open the project directory**

```bash
cd Student-Performance-Prediction
```

**Step 3: Install the required libraries**

```bash
pip install -r requirements.txt
```

**Step 4: Run the Streamlit application**

```bash
streamlit run app.py
```

The application will open in your browser.

## Live Application

[EduMetric — Student Performance Prediction]([https://student-performance-prediction-iwgxaur5g8o7n8bh23qfwf.streamlit.app/](https://student-performance-prediction-4m44ypdzebk8t9ddo3ejwn.streamlit.app/))

## GitHub Repository

[Student Performance Prediction — GitHub](https://github.com/prkrt08/Student-Performance-Prediction)

## Future Improvements

- Improve prediction accuracy and failure detection.
- Add explainable AI to understand prediction results.
- Evaluate models using cross-validation and additional unseen data.
- Add more student performance indicators.
- Improve the user interface and prediction reports.

## Limitations

- Predictions are estimates and not guaranteed academic results.
- Model performance may vary for students whose data differs from the training dataset.
- The regression and classification models operate independently, so their predictions may occasionally disagree.
- The application should not be used as the sole basis for real academic decisions.

## Conclusion

EduMetric demonstrates how Machine Learning can be used to analyze student information and estimate academic performance. It combines regression and classification techniques in an interactive web application to support academic performance analysis.

**Project Name:** EduMetric — Student Performance Prediction

**Developed using Python, Scikit-learn and Streamlit.**
