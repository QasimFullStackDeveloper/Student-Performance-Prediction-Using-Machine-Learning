# Student Performance Prediction (Group 22)

This folder contains all required assignment deliverables in beginner-friendly form.

## Ready deliverables
- `deliverables/notebook/Student_Performance_Prediction.ipynb`
- `deliverables/report/Student_Performance_Project_Report.md`
- `deliverables/slides/Student_Performance_Presentation.pptx`
- `deliverables/viva/Viva_Preparation_QA.md`
- `deliverables/docs/Beginner_Glossary.md`
- `deliverables/docs/What_We_Did_Explained.md`
- `deliverables/model_use/predict_student_pass_fail.py`

## Fastest submission flow
1. Keep your final Colab `.ipynb` download.
2. Use the completed report file directly.
3. Open the generated `.pptx` and optionally add notebook screenshots.
4. Practice viva from the Q/A sheet.

## Key project decision
- Target is binary `pass_fail`:
  - `avg_score = (math score + reading score + writing score) / 3`
  - `pass_fail = 1 if avg_score >= 50 else 0`

## Local-only environment policy
No global install required. Everything can run in `.venv` in this project folder.

### Create local environment
```powershell
./setup_local_venv.ps1
```

### Run one-student prediction demo
```powershell
.\.venv\Scripts\python.exe deliverables/model_use/predict_student_pass_fail.py
```

## Notes
- This project is a classification model, not a chatbot.
- It predicts `PASS/FAIL` from input profile values; it does not answer open-ended questions.
