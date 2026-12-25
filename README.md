# HealthInsight AI – Healthcare Intelligence Platform

A healthcare analytics + AI portfolio project by **Yashim Ibrahim**, Junior Data Analyst based in Kaduna, Nigeria.

> **Synthetic sample data:** 2,000 generated patient records for learning/portfolio demonstration. Not real patients, hospitals or clinical advice. The risk model is a demonstration, not a medical device.

## Live dashboard
Interactive dashboard (GitHub Pages): https://spynext.github.io/healthinsight-ai/

## Overview
HealthInsight AI combines hospital operations analytics with a transparent AI readmission-risk model:
- Patient flow: waiting time, length of stay, satisfaction, cost
- Department & facility performance
- Condition burden
- **AI risk scoring:** logistic regression trained in pure Python (gradient descent, no black-box library), scored for every patient with Low / Medium / High risk bands

## Key results (synthetic data)
| KPI | Value |
|---|---|
| Patients | 2,000 |
| 30-day readmission rate | 22.75% |
| Average wait | 64.2 minutes |
| Average length of stay | 2.69 days |
| Average satisfaction | 3.82 / 5 |
| High-risk patients flagged | 321 |
| Model test AUC | 0.696 |

Emergency has the highest readmission rate (33.97%), so follow-up and discharge planning there would be the first improvement priority.

![Readmission by department](images/readmission_by_department.svg)

## Files
- `index.html` — interactive dashboard + AI risk calculator
- `data/patients.csv` — synthetic patient dataset (2,000 records)
- `data/patients_scored.csv` — same data with AI risk score & band
- `data/summary.json` — KPI + model summary
- `sql/analysis_queries.sql` — SQL KPI, segmentation & risk queries
- `notebooks/analysis.py` — reproducible Python analysis
- `src/risk_model.py` — logistic-regression training & scoring (pure Python)
- `images/readmission_by_department.svg` — KPI chart

## Skills demonstrated
SQL aggregation, Python analysis, machine learning (logistic regression, AUC evaluation), KPI design, segmentation, data visualisation, interactive dashboarding, healthcare analytics, documentation.

## Connect
- LinkedIn: https://linkedin.com/in/yashim-ibrahim
- GitHub: https://github.com/SPYNEXT
