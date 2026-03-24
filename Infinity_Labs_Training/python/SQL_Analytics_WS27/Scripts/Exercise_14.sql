USE SQL_Analytics;

SELECT sa.code_presentation, CASE WHEN sv.id_site IS NULL THEN 0 ELSE 1 END AS has_vle_activity, AVG(sa.score) AS Avg_Score
FROM studentAssessment AS sa LEFT JOIN studentVle AS sv ON sa.id_student = sv.id_student GROUP BY sa.code_presentation, has_vle_activity;