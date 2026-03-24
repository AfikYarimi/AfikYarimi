USE SQL_Analytics;

SELECT si.region, AVG(sv.sum_click) FROM studentInfo AS si JOIN studentVle AS sv ON  si.id_student=sv.id_student GROUP BY si.region;
SELECT si.gender, AVG(sv.sum_click) FROM studentInfo AS si JOIN studentVle AS sv ON  si.id_student=sv.id_student GROUP BY si.gender;
SELECT si.age_band, AVG(sv.sum_click) FROM studentInfo AS si JOIN studentVle AS sv ON  si.id_student=sv.id_student GROUP BY si.age_band;
SELECT si.disability, AVG(sv.sum_click) FROM studentInfo AS si JOIN studentVle AS sv ON  si.id_student=sv.id_student GROUP BY si.disability;
SELECT si.studied_credits, AVG(sv.sum_click) FROM studentInfo AS si JOIN studentVle AS sv ON  si.id_student=sv.id_student GROUP BY si.studied_credits ORDER BY si.studied_credits; 