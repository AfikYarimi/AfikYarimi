USE SQL_Analytics;

WITH tempAssessmentsExamCorr(id_student, weighted_exam, weighted_assessments) AS(
SELECT 
	sa.id_student,
	SUM(CASE WHEN a.assessment_type='Exam' THEN sa.score*a.weight ELSE 0 END) / NULLIF(SUM(CASE WHEN a.assessment_type='Exam' THEN a.weight ELSE 0 END),0) AS weighted_exam,
	SUM(CASE WHEN a.assessment_type!='Exam' THEN sa.score*a.weight ELSE 0 END) / NULLIF(SUM(CASE WHEN a.assessment_type!='Exam' THEN a.weight ELSE 0 END),0) AS weighted_assessments
FROM assessments AS a JOIN studentAssessment AS sa ON a.id_assessment=sa.id_assessment GROUP BY sa.id_student)
SELECT 
    (COUNT(*) * SUM(weighted_exam * weighted_assessments) - SUM(weighted_exam) * SUM(weighted_assessments)) /
    SQRT((COUNT(*) * SUM(weighted_exam * weighted_exam) - SUM(weighted_exam) * SUM(weighted_exam)) * (COUNT(*) * SUM(weighted_assessments * weighted_assessments) - SUM(weighted_assessments) * SUM(weighted_assessments))
    ) AS correlation
FROM tempAssessmentsExamCorr WHERE weighted_exam IS NOT NULL AND weighted_assessments IS NOT NULL;

SELECT "Correlation=0.671, Y there is a significance correlation between assessments and exams results" AS Message;