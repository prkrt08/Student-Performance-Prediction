EduMetric --- Student Performance Prediction
EduMetric is a machine learning web application that estimates a
student's final academic score and predicts whether the student is
likely to PASS or FAIL. Users enter student, family, academic,
and lifestyle information through a Streamlit interface and receive an
instant prediction.
Note: This project is intended for educational and demonstration
purposes. Predictions are estimates, not official grades or guarantees
of a student's future performance.

Features
- Predicts estimated final marks (out of 20).
- Predicts the student's result as PASS or FAIL.
- Accepts student, family, academic, and personal/lifestyle inputs.
- Provides an interactive web interface built with Streamlit.
- Uses saved machine learning models for predictions.
Machine Learning Approach
The project uses two separate supervised learning models:

  Task                   Algorithm                  Output
  Score prediction       Linear Regression          Estimated final marks (G3)
Pass/fail prediction   Random Forest Classifier   PASS or FAIL

The pass/fail target is created using the rule:
- G3 >= 10 → PASS (1)
- G3 < 10 → FAIL (0)
Model evaluation
The models were evaluated on a held-out test set after training on the
training split.

  Metric                      Result
  Classification accuracy     92.31%
Precision                   95.18%
Recall                      95.76%
F1-score                    95.47%
Regression MAE                0.89
Regression R²               0.8178

Understanding the regression metrics: - MAE of 0.89 means the
predictions differ from the actual marks by about 0.89 marks on average
in the test set. - R² of 0.8178 means the regression model explains
approximately 81.78% of the variation in the test-set marks.

The classification confusion matrix was:
[[22,  8],
 [ 7, 158]]
With 0 = FAIL and 1 = PASS, the model correctly identified 22 actual
FAIL cases and 158 actual PASS cases. It incorrectly predicted PASS for
8 actual FAIL cases and FAIL for 7 actual PASS cases. The reported
recall is for the positive class (PASS).
Dataset
The application uses student-mat.csv, a semicolon-separated student
performance dataset. The target column is G3, representing the final
grade. The other columns are used as model inputs.

The input data includes categories such as: - Student and family
information - Parents' education and occupations - Study time and past
failures - School and family support - Activities and lifestyle
information - Previous grades (G1 and G2) - Absences

The application limits the absences input to 32, matching the current
interface.
Project files
The repository should contain the following files:
Student-Performance-Prediction/
├── app.py
├── student-mat.csv
├── regression_model.pkl
├── classification_model.pkl
├── feature_columns.pkl
├── requirements.txt
└── README.md
- app.py --- Streamlit application.
- student-mat.csv --- dataset used by the application.
- regression_model.pkl --- saved Linear Regression model.
- classification_model.pkl --- saved Random Forest classifier.
- feature_columns.pkl --- training feature-column order used during
  prediction.
- requirements.txt --- Python dependencies.
Run locally
1. Clone the repository:
   git clone https://github.com/prkrt08/Student-Performance-Prediction.git
   cd Student-Performance-Prediction
2. Create and activate a virtual environment (recommended):
   python -m venv .venv
   Windows:
   .venv\Scripts\activate
   macOS/Linux:
   source .venv/bin/activate
3. Install the dependencies:
   pip install -r requirements.txt
4. Start the application:
   streamlit run app.py
5. Open the local URL shown in the terminal.
Live application
Open EduMetric --- Student Performance
Prediction
Deployment
The application is deployed using Streamlit Community Cloud and
connected to the GitHub repository:

GitHub
repository

The saved model files and feature_columns.pkl must be kept in the
location expected by app.py. If the model files are replaced, restart
the Streamlit app if necessary so the updated models are loaded.
Limitations
- Model predictions are estimates based on patterns in the training
  dataset.
- Four manually tried examples are useful for checking the app's
  behavior, but they do not prove that the model is perfect.
- The classification and regression models are trained separately, so
  their outputs may occasionally disagree.
- The model may perform differently on students or data distributions
  not represented in the training dataset.
- This application should not be used as the sole basis for real
  academic decisions.
Future improvements
- Improve detection of students who are at risk of failing.
- Evaluate the model using cross-validation and additional unseen
  data.
- Add clearer explanations of the factors influencing predictions.
- Monitor performance on new data and retrain when appropriate.
- Add automated checks to flag disagreement between the score and
  pass/fail predictions.
Author
Created as a machine learning project to practice data preprocessing,
model training, evaluation, saving trained models, and deploying a
prediction application.
EduMetric --- Turning student data into academic performance
estimates.
