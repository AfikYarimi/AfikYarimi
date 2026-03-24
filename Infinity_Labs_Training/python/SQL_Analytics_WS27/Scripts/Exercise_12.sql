USE SQL_Analytics;

SELECT date_unregistration, code_presentation, COUNT(*) AS Num_of_Records, AVG(COUNT(*)) OVER(ROWS BETWEEN 3 PRECEDING AND 3 FOLLOWING) AS Rolling_Num_of_Records
FROM studentRegistration WHERE date_unregistration IS NOT NULL GROUP BY date_unregistration, code_presentation ORDER BY code_presentation, date_unregistration;