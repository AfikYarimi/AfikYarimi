USE SQL_Analytics;
SELECT  a.code_presentation, AVG(sa.score) FROM studentAssessment AS sa JOIN assessments AS a ON sa.id_assessment=a.id_assessment GROUP BY code_presentation;