USE SQL_Analytics;

SELECT si.studied_credits, SUM(sa.score * a.weight) / NULLIF(SUM(a.weight), 0) AS Weighted_Avg_Score, AVG(AVG(sa.score))
OVER(ORDER BY studied_credits ROWS BETWEEN 3 PRECEDING AND 3 FOLLOWING) AS Rolling_Avg_Window_Score
FROM studentInfo AS si JOIN studentAssessment AS sa ON si.id_student=sa.id_student JOIN assessments AS a ON sa.id_assessment=a.id_assessment
GROUP BY si.studied_credits ORDER BY si.studied_credits;