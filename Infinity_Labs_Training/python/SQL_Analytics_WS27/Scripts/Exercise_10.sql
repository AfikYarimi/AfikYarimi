USE SQL_Analytics;

SELECT code_presentation, Courses_per_Semester, COUNT(*) AS Num_Students FROM(
SELECT sa.id_student, a.code_presentation, COUNT(DISTINCT a.code_module) AS Courses_per_Semester FROM studentAssessment AS sa JOIN assessments AS a ON  sa.id_assessment=a.id_assessment
GROUP BY sa.id_student, a.code_presentation ORDER BY sa.id_student, a.code_presentation) AS student
GROUP BY code_presentation, Courses_per_Semester ORDER BY CASE code_presentation 
	WHEN '2013J' THEN 1 
	WHEN '2013B' THEN 2
	WHEN '2014J' THEN 3
	WHEN '2014B' THEN 4
	ELSE 5
END;