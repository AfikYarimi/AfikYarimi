USE SQL_Analytics;

SELECT sv.sum_click, AVG(sa.score) AS Average_Score, AVG(AVG(sa.score)) OVER(ROWS BETWEEN 3 PRECEDING AND 3 FOLLOWING) AS Rolling_Avg_Score,
COUNT(*) AS Num_of_Records FROM studentVle AS sv JOIN studentAssessment AS sa ON sv.id_student=sa.id_student 
GROUP BY sv.sum_click ORDER BY sv.sum_click;