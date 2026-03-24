USE SQL_Analytics;
SELECT sr.date_registration, AVG(sa.score) AS Avg_Score, AVG(AVG(sa.score)) OVER(ORDER BY sr.date_registration ROWS BETWEEN 3 PRECEDING AND 3 FOLLOWING) AS Rolling_Avg_Window_Score
FROM studentRegistration AS sr JOIN studentAssessment AS sa ON sr.id_student=sa.id_student
JOIN studentInfo AS si ON sr.code_module=si.code_module AND sr.code_presentation=si.code_presentation AND sr.id_student=si.id_student WHERE sr.date_registration > 0
GROUP BY sr.date_registration ORDER BY sr.date_registration;