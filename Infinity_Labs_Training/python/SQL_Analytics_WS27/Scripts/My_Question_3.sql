USE SQL_Analytics;
SELECT si.studied_credits, AVG(sa.score) AS Avg_Score, AVG(AVG(sa.score)) OVER(ORDER BY studied_credits ROWS BETWEEN 3 PRECEDING AND 3 FOLLOWING) AS Rolling_Avg_Window_Score 
FROM studentAssessment AS sa JOIN studentInfo AS si ON sa.id_student=si.id_student GROUP BY si.studied_credits ORDER BY si.studied_credits;