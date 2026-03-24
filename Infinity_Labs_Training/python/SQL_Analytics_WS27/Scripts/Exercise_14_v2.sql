USE SQL_Analytics;

SELECT mc.code_module, CASE WHEN mc.clicks IS NULL THEN 0 ELSE 1 END AS has_vle_activity, SUM(sa.score * a.weight) / NULLIF(SUM(a.weight), 0) AS Weighted_Avg_Score
FROM studentAssessment AS sa
LEFT JOIN (SELECT code_module, id_student, SUM(sum_click) AS clicks FROM studentVle GROUP BY code_module, id_student) AS mc ON sa.id_student=mc.id_student
JOIN assessments AS a ON sa.id_assessment=a.id_assessment
GROUP BY mc.code_module, has_vle_activity;