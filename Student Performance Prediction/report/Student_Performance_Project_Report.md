# Student Performance Prediction - Final Project Report (Group 22)

## 1. Objective
The objective of this project is to predict whether a student will **pass** or **fail** based on demographic and education-related factors.

We converted the problem into binary classification by creating a target label:
- `avg_score = (math score + reading score + writing score) / 3`
- `pass_fail = 1 if avg_score >= 50 else 0`

## 2. Dataset
- Source: Kaggle `students-performance-in-exams`
- File used: `StudentsPerformance.csv`
- Rows: `1000`
- Columns: `8`

Columns:
- gender
- race/ethnicity
- parental level of education
- lunch
- test preparation course
- math score
- reading score
- writing score

Data quality checks:
- Missing values: `0` in all columns
- Duplicate rows: `0`
- Score columns are numeric and valid

## 3. EDA (Exploratory Data Analysis)
### 3.1 Dataset Overview
- Shape: `(1000, 8)`
- Categorical columns: 5
- Numeric columns: 3 (math, reading, writing)

### 3.2 Missing Value Analysis
No missing values were found.

### 3.3 Statistical Summary (from notebook)
- Math score: mean `66.09`, std `15.16`, min `0`, max `100`
- Reading score: mean `69.17`, std `14.60`, min `17`, max `100`
- Writing score: mean `68.05`, std `15.20`, min `10`, max `100`

### 3.4 Visual Analysis
- Histograms show approximately bell-shaped distributions for scores.
- Boxplots show a few low-score outliers.
- Scatter plot (reading vs writing) shows strong positive relationship.
- Correlation heatmap:
  - math-reading: `0.82`
  - math-writing: `0.80`
  - reading-writing: `0.95`
- Gender and parental education plots show noticeable performance differences across groups.

## 4. Preprocessing
- Created target label `pass_fail` from average score.
- Class distribution:
  - Pass (`1`): `89.7%`
  - Fail (`0`): `10.3%`
- Selected features: `gender`, `race/ethnicity`, `parental level of education`, `lunch`, `test preparation course`
- Applied one-hot encoding for categorical features.
- Train/test split: `80/20` with stratification (`800 train`, `200 test`).
- Scaling step was included in the pipeline structure.

## 5. Models Implemented
As required by assignment:
- Logistic Regression
- Random Forest
- SVM (RBF kernel)

## 6. Evaluation Metrics and Results
Metrics used:
- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix
- ROC-AUC

### 6.1 Model Comparison Table
| Model | Accuracy | Precision | Recall | F1-score | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 0.895 | 0.8950 | 1.0000 | 0.9446 | 0.7968 |
| SVM | 0.895 | 0.8950 | 1.0000 | 0.9446 | 0.5395 |
| Random Forest | 0.875 | 0.8969 | 0.9721 | 0.9330 | 0.6579 |

### 6.2 Confusion Matrix Summary
- Logistic Regression: `[[0, 21], [0, 179]]`
- SVM: `[[0, 21], [0, 179]]`
- Random Forest: `[[1, 20], [5, 174]]`

Interpretation:
- Dataset is imbalanced (many pass, fewer fail).
- Models performed very well on pass class but weakly on fail class.
- Therefore, only accuracy is not enough; precision/recall/F1 and confusion matrix were also analyzed.

## 7. Best Model Selection
Final selected model: **Logistic Regression**.

Reason:
- Highest F1-score (tied with SVM).
- Highest ROC-AUC among top F1 models.
- Stable baseline model and easy to explain in viva.

## 8. Conclusion
This project successfully implemented the complete ML pipeline for student performance prediction using three required classification models.

Key findings:
- Demographic and education-related features can provide useful signal for pass/fail prediction.
- Logistic Regression gave the best overall balance for this setup.
- Class imbalance is an important limitation and affects failure-class detection.

## 9. Real-World Use
A school can use this model to:
- Flag students who may be at risk of failing.
- Prioritize counseling or academic support resources.
- Monitor impact of test preparation and socioeconomic factors.

## 10. Limitations and Future Work
Limitations:
- Dataset has limited features (no attendance, study hours, mental health, etc.).
- Pass/fail threshold (>=50) is a simplified policy.
- Class imbalance reduces failure-class detection quality.

Future work:
- Add richer academic/behavioral features.
- Use imbalance-aware methods (`class_weight`, resampling).
- Tune models and decision threshold for better fail detection.
