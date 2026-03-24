USE SQL_Analytics;

SELECT a.weight, AVG(sa.score) AS Average_Score, AVG(AVG(sa.score)) OVER(ROWS BETWEEN 2 PRECEDING AND 2 FOLLOWING) As Rolling_Avg_Score
FROM studentAssessment AS sa JOIN assessments AS a ON sa.id_assessment=a.id_assessment
WHERE assessment_type!='Exam' GROUP BY weight ORDER BY weight;