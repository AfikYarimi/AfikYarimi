USE SQL_Analytics;
SELECT num_of_prev_attempts, COUNT(*) AS Num_of_Students, COUNT(*) / LAG(COUNT(*)) OVER (ORDER BY num_of_prev_attempts) AS Failure_Ratio_to_Prev_Num_Attemps
FROM studentInfo GROUP BY num_of_prev_attempts ORDER BY num_of_prev_attempts;