USE SQL_Analytics;

SET profiling = 1;

SELECT mc.code_module, CASE WHEN mc.clicks IS NULL THEN 0 ELSE 1 END AS has_vle_activity, SUM(sa.score * a.weight) / NULLIF(SUM(a.weight), 0) AS Weighted_Avg_Score
FROM studentAssessment AS sa
LEFT JOIN (SELECT code_module, id_student, SUM(sum_click) AS clicks FROM studentVle GROUP BY code_module, id_student) AS mc ON sa.id_student=mc.id_student
JOIN assessments AS a ON sa.id_assessment=a.id_assessment
GROUP BY mc.code_module, has_vle_activity;

SHOW PROFILES;

SELECT "56.65 sec w/o Indexes" As Message;

CREATE INDEX idx_studentVle_student_module ON studentVle (id_student, code_module);
CREATE INDEX idx_studentAssessment_student ON studentAssessment (id_student, id_assessment);
DROP INDEX idx_studentAssessment_student ON studentAssessment;
CREATE INDEX idx_assessments_assessment ON assessments (id_assessment);
CREATE INDEX idx_studentAssessment_student ON studentAssessment (id_student);
CREATE INDEX idx_studentAssessment_assessment ON studentAssessment(id_assessment);

SET profiling = 1;

SELECT mc.code_module, CASE WHEN mc.clicks IS NULL THEN 0 ELSE 1 END AS has_vle_activity, SUM(sa.score * a.weight) / NULLIF(SUM(a.weight), 0) AS Weighted_Avg_Score
FROM studentAssessment AS sa
LEFT JOIN (SELECT code_module, id_student, SUM(sum_click) AS clicks FROM studentVle GROUP BY code_module, id_student) AS mc ON sa.id_student=mc.id_student
JOIN assessments AS a ON sa.id_assessment=a.id_assessment
GROUP BY mc.code_module, has_vle_activity;

SHOW PROFILES;

SELECT "58.93 sec w/o Indexes" As Message;

EXPLAIN SELECT id_assessment FROM assessments;
