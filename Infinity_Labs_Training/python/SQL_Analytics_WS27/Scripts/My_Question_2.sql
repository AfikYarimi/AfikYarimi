USE SQL_Analytics;
SELECT a.assessment_type, AVG(sa.score) FROM studentAssessment AS sa JOIN assessments AS a ON sa.id_assessment=a.id_assessment GROUP BY a.assessment_type;