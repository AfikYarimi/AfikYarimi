USE SQL_Analytics;

SELECT  a.code_presentation, SUM(sa.score * a.weight) / NULLIF(SUM(a.weight), 0) AS Weighted_Avg_Score, COUNT(*) AS Num_of_Records FROM studentAssessment AS sa
JOIN assessments AS a ON sa.id_assessment=a.id_assessment
GROUP BY a.code_presentation ORDER BY CASE a.code_presentation 
	WHEN '2013J' THEN 1 
	WHEN '2013B' THEN 2
	WHEN '2014J' THEN 3
	WHEN '2014B' THEN 4
	ELSE 5
END;