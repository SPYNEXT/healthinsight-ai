-- HealthInsight AI: Healthcare Intelligence Platform (synthetic data)
-- 1. Overall KPIs
SELECT COUNT(*) AS patients,
       ROUND(100.0*AVG(readmitted_30d),2) AS readmission_rate_pct,
       ROUND(AVG(wait_minutes),1) AS avg_wait_minutes,
       ROUND(AVG(length_of_stay_days),2) AS avg_los_days,
       ROUND(AVG(satisfaction),2) AS avg_satisfaction,
       SUM(cost_ngn) AS total_cost_ngn
FROM patients;

-- 2. Readmission by department
SELECT department, COUNT(*) AS patients,
       ROUND(100.0*AVG(readmitted_30d),2) AS readmission_pct,
       ROUND(AVG(wait_minutes),1) AS avg_wait
FROM patients GROUP BY department ORDER BY readmission_pct DESC;

-- 3. Facility performance
SELECT facility, COUNT(*) AS patients,
       ROUND(100.0*AVG(readmitted_30d),2) AS readmission_pct,
       ROUND(AVG(satisfaction),2) AS avg_satisfaction
FROM patients GROUP BY facility ORDER BY avg_satisfaction DESC;

-- 4. Condition burden
SELECT condition, COUNT(*) AS cases, ROUND(AVG(cost_ngn)) AS avg_cost_ngn
FROM patients GROUP BY condition ORDER BY cases DESC;

-- 5. AI risk bands (scored table)
SELECT risk_band, COUNT(*) AS patients,
       ROUND(100.0*AVG(readmitted_30d),2) AS actual_readmission_pct,
       ROUND(AVG(ai_risk_score),3) AS avg_risk_score
FROM patients_scored GROUP BY risk_band ORDER BY avg_risk_score DESC;

-- 6. Monthly trend
SELECT month, COUNT(*) AS patients,
       ROUND(100.0*AVG(readmitted_30d),2) AS readmission_pct
FROM patients GROUP BY month ORDER BY month;

-- 7. High-risk follow-up list
SELECT patient_id, age, department, condition, ai_risk_score
FROM patients_scored WHERE risk_band='High'
ORDER BY ai_risk_score DESC LIMIT 50;
