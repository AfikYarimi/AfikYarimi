USE Testing;

SELECT * FROM numbers;

SELECT n1.n AS num1, n2.n AS num2 FROM numbers AS n1
CROSS JOIN numbers as n2
WHERE
	n1.n > n2.n AND
	n2.n > 1 AND
	NOT EXISTS(
SELECT * FROM numbers as n3 WHERE
	n3.n > 1 AND
	n3.n <= LEAST(n1.n, n2.n) AND
	n1.n % n3.n = 0 AND
	n2.n % n3.n = 0)
ORDER BY num1, num2;