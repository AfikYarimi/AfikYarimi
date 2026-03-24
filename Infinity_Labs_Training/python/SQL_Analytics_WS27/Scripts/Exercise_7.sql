USE SQL_Analytics;
ALTER TABLE studentAssessment ADD COLUMN code_presentation VARCHAR(50);
UPDATE studentAssessment as sa INNER JOIN assessments AS a ON sa.id_assessment=a.id_assessment SET sa.code_presentation=a.code_presentation;
SELECT code_presentation, AVG(score) AS Average_Score FROM studentAssessment GROUP BY code_presentation ORDER BY CASE code_presentation 
	WHEN '2013J' THEN 1 
	WHEN '2013B' THEN 2
	WHEN '2014J' THEN 3
	WHEN '2014B' THEN 4
	ELSE 5
END;