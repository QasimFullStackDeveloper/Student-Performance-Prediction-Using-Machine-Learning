# How to Run the Prediction Script

## Purpose
This script trains the Logistic Regression model and lets you enter one student profile to get pass/fail prediction.

## File
`deliverables/model_use/predict_student_pass_fail.py`

## Steps (local)
1. Ensure `StudentsPerformance.csv` is in project root folder.
2. Run local environment setup:
   - `./setup_local_venv.ps1`
3. Run script:
   - `.\.venv\Scripts\python.exe deliverables/model_use/predict_student_pass_fail.py`

## Expected output
- Prediction: PASS or FAIL
- Probability of PASS

## Note
This is a classifier, not a chatbot. It answers only one type of question: pass/fail prediction from input features.
