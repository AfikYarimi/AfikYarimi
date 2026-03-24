USE SQL_Analytics;

SELECT si.region, AVG(sa.score) AS Avg_Score FROM studentInfo AS si JOIN studentAssessment AS sa ON sa.id_student=si.id_student GROUP BY si.region;
SELECT si.gender, AVG(sa.score) AS Avg_Score FROM studentInfo AS si JOIN studentAssessment AS sa ON sa.id_student=si.id_student GROUP BY si.gender;
SELECT si.age_band, AVG(sa.score) AS Avg_Score FROM studentInfo AS si JOIN studentAssessment AS sa ON sa.id_student=si.id_student GROUP BY si.age_band;
SELECT si.disability, AVG(sa.score) AS Avg_Score FROM studentInfo AS si JOIN studentAssessment AS sa ON sa.id_student=si.id_student GROUP BY si.disability;
SELECT si.studied_credits, AVG(sa.score) AS Avg_Score FROM studentInfo AS si JOIN studentAssessment AS sa ON sa.id_student=si.id_student GROUP BY si.studied_credits;