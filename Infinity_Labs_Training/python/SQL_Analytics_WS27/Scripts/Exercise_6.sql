USE SQL_Analytics;
SELECT * FROM assessments WHERE assessment_type!='Exam';
ALTER TABLE studentAssessment ADD COLUMN assessment_type VARCHAR(50);
ALTER TABLE studentAssessment ADD COLUMN weight DOUBLE;
UPDATE studentAssessment AS sa INNER JOIN assessments AS a ON sa.id_assessment=a.id_assessment SET sa.assessment_type=a.assessment_type, sa.weight=a.weight;
SELECT * FROM studentAssessment;
CREATE  TABLE assessmentsExamCorr AS
SELECT 
	id_student,
	SUM(CASE WHEN assessment_type='Exam' THEN score*weight ELSE 0 END) / NULLIF(SUM(CASE WHEN assessment_type='Exam' THEN weight ELSE 0 END),0) AS weighted_exam,
	SUM(CASE WHEN assessment_type!='Exam' THEN score*weight ELSE 0 END) / NULLIF(SUM(CASE WHEN assessment_type!='Exam' THEN weight ELSE 0 END),0) AS weighted_assessments
FROM studentAssessment
GROUP BY id_student;
SELECT 
    (COUNT(*) * SUM(weighted_exam * weighted_assessments) - SUM(weighted_exam) * SUM(weighted_assessments)) /
    SQRT((COUNT(*) * SUM(weighted_exam * weighted_exam) - SUM(weighted_exam) * SUM(weighted_exam)) * (COUNT(*) * SUM(weighted_assessments * weighted_assessments) - SUM(weighted_assessments) * SUM(weighted_assessments))
    ) AS correlation
FROM assessmentsExamCorr WHERE weighted_exam IS NOT NULL AND weighted_assessments IS NOT NULL;
SELECT "Correlation=0.671, Y there is a significance correlation between assessments and exams results" AS Message;
