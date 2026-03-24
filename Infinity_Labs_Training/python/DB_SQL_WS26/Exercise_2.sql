CREATE DATABASE Computer_Firm;
USE Computer_Firm;

SOURCE /home/afik/git/python/DB_SQL_WS26/computer_mysql_scripts.sql;
SHOW FULL TABLES;

SELECT 'Exercise - (1)' AS Message;
SELECT DISTINCT manufacturer FROM Product WHERE type = 'Printer';

SELECT 'Exercise - (2)' AS Message;
SELECT model, speed, hd FROM PC WHERE price <= 500;

SELECT 'Exercise - (3)' AS Message;
SELECT model, ram, screen FROM Laptop WHERE price >= 1000;

SELECT 'Exercise - (4)' AS Message;
SELECT DISTINCT color FROM Printer;

SELECT 'Exercise - (5)' AS Message;
SELECT model, price FROM Printer WHERE price = (SELECT MAX(price) FROM Printer);

SELECT 'Exercise - (6)' AS Message;
SELECT model FROM Laptop WHERE speed < (SELECT MIN(speed) FROM PC);

SELECT 'Exercise - (7)' AS Message;
SELECT * FROM Laptop WHERE model LIKE '17%';

SELECT 'Exercise - (8)' AS Message;
SELECT model, speed, ram, hd, price FROM PC
UNION
SELECT model, speed, ram, hd, price FROM Laptop;

SELECT 'Exercise - (9)' AS Message;
SELECT Product.manufacturer, Laptop.speed FROM Laptop INNER JOIN Product ON Product.model = Laptop.model AND Laptop.hd >= 10;

SELECT 'Exercise - (10)' AS Message;
SELECT Laptop.model, Laptop.price FROM Laptop LEFT JOIN Product ON Laptop.model = Product.model AND Product.manufacturer = 'B'
UNION
SELECT PC.model, PC.price FROM PC LEFT JOIN Product ON PC.model = Product.model AND Product.manufacturer = 'B'
UNION
SELECT Printer.model, Printer.price FROM Printer LEFT JOIN Product ON Printer.model = Product.model AND Product.manufacturer = 'B';

SELECT 'Exercise - (11)' AS Message;
SELECT PC.*, Product.manufacturer FROM PC JOIN Product ON PC.model = Product.model
WHERE PC.price = (SELECT MAX(PC2.price) FROM PC AS PC2 JOIN Product AS P2 ON PC2.model = P2.model WHERE P2.manufacturer = Product.manufacturer);

SELECT 'EXERcise - (12)' AS Message;
ALTER TABLE PC
ADD COLUMN price_updated DECIMAL(12,2);
UPDATE PC
SET price_updated = price + 100.00
WHERE model = 1232;
SELECT * FROM PC;
