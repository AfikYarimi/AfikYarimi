USE Testing;

SELECT * FROM numbers;

SELECT DISTINCT n1.n FROM numbers AS n1
WHERE NOT EXISTS(
SELECT 1 FROM numbers AS n2 WHERE
	n1.n > n2.n AND 
	n2.n > 1 AND 
	n1.n % n2.n = 0
);