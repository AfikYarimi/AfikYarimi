USE SQL_Analytics;

SELECT si.studied_credits, AVG(sa.score) AS Avg_Score, AVG(AVG(sa.score)) OVER(ORDER BY studied_credits ROWS BETWEEN 3 PRECEDING AND 3 FOLLOWING) AS Rolling_Avg_Window_Score 
FROM studentInfo AS si JOIN studentAssessment AS sa ON si.id_student=sa.id_student
JOIN courses AS c ON si.code_module=c.code_module AND si.code_presentation=c.code_presentation GROUP BY si.studied_credits ORDER BY si.studied_credits;