-- ================================================
-- DATABASE CREATION AND INITIALIZATION
-- ================================================
CREATE DATABASE IF NOT EXISTS DataDigger;
USE DataDigger;

-- ================================================
-- TABLES SETUP (WITH PRIMARY & FOREIGN KEYS)
-- ================================================

-- 1. Customers Table
CREATE TABLE Customers (
    CustomerID INT PRIMARY KEY AUTO_INCREMENT,
    Name VARCHAR(100) NOT NULL,
    Email VARCHAR(100) UNIQUE NOT NULL,
    Address VARCHAR(255) NOT NULL
);

-- 3. Products Table (पहले बनाया ताकि Foreign Key एरर न आए)
CREATE TABLE Products (
    ProductID INT PRIMARY KEY AUTO_INCREMENT,
    ProductName VARCHAR(100) NOT NULL,
    Price DECIMAL(10, 2) NOT NULL,
    Stock INT NOT NULL
);

-- 2. Orders Table
CREATE TABLE Orders (
    OrderID INT PRIMARY KEY AUTO_INCREMENT,
    CustomerID INT,
    OrderDate DATE NOT NULL,
    TotalAmount DECIMAL(10, 2) NOT NULL,
    FOREIGN KEY (CustomerID) REFERENCES Customers(CustomerID) ON DELETE CASCADE
);

-- 4. OrderDetails Table
CREATE TABLE OrderDetails (
    OrderDetailID INT PRIMARY KEY AUTO_INCREMENT,
    OrderID INT,
    ProductID INT,
    Quantity INT NOT NULL,
    SubTotal DECIMAL(10, 2) NOT NULL,
    FOREIGN KEY (OrderID) REFERENCES Orders(OrderID) ON DELETE CASCADE,
    FOREIGN KEY (ProductID) REFERENCES Products(ProductID) ON DELETE CASCADE
);


-- ================================================
-- 1. CUSTOMERS TABLE QUERIES & DATA INSERTION
-- ================================================

-- कम से कम 5 सैंपल कस्टमर्स इन्सर्ट करना
INSERT INTO Customers (Name, Email, Address) VALUES
('Alice Smith', 'alice@example.com', '123 Elm St, Mumbai'),
('Bob Jones', 'bob@example.com', '456 Oak St, Delhi'),
('Charlie Brown', 'charlie@example.com', '789 Pine St, Bangalore'),
('Alice Johnson', 'alice.j@example.com', '101 Maple St, Pune'),
('Eva Green', 'eva@example.com', '202 Birch St, Chennai');

-- सभी कस्टमर्स की डिटेल्स देखना
SELECT * FROM Customers;

-- कस्टमर का एड्रेस अपडेट करना
UPDATE Customers 
SET Address = '555 New Lane, Mumbai' 
WHERE CustomerID = 1;

-- CustomerID का उपयोग करके कस्टमर को डिलीट करना
DELETE FROM Customers 
WHERE CustomerID = 5;

-- उन सभी कस्टमर्स को दिखाना जिनका नाम 'Alice' है
SELECT * FROM Customers 
WHERE Name LIKE 'Alice%';


-- ================================================
-- 2. ORDERS TABLE QUERIES & DATA INSERTION
-- ================================================

-- कम से कम 5 सैंपल ऑर्डर्स इन्सर्ट करना
INSERT INTO Orders (CustomerID, OrderDate, TotalAmount) VALUES
(1, CURDATE(), 1500.00),
(2, CURDATE() - INTERVAL 10 DAY, 2500.00),
(3, CURDATE() - INTERVAL 45 DAY, 450.00), -- 30 दिनों से पुराना
(4, CURDATE() - INTERVAL 15 DAY, 1200.00),
(1, CURDATE() - INTERVAL 5 DAY, 800.00);

-- किसी खास कस्टमर (उदा. CustomerID = 1) के सभी ऑर्डर्स देखना
SELECT * FROM Orders 
WHERE CustomerID = 1;

-- ऑर्डर का टोटल अमाउंट अपडेट करना
UPDATE Orders 
SET TotalAmount = 1650.00 
WHERE OrderID = 1;

-- OrderID का उपयोग करके ऑर्डर डिलीट करना
DELETE FROM Orders 
WHERE OrderID = 3;

-- पिछले 30 दिनों में दिए गए ऑर्डर्स देखना
SELECT * FROM Orders 
WHERE OrderDate >= CURDATE() - INTERVAL 30 DAY;

-- Highest, Lowest और Average ऑर्डर अमाउंट देखना (Aggregate Functions)
SELECT 
    MAX(TotalAmount) AS HighestOrderAmount,
    MIN(TotalAmount) AS LowestOrderAmount,
    AVG(TotalAmount) AS AverageOrderAmount
FROM Orders;


-- ================================================
-- 3. PRODUCTS TABLE QUERIES & DATA INSERTION
-- ================================================

-- कम से कम 5 सैंपल प्रोडक्ट्स इन्सर्ट करना
INSERT INTO Products (ProductName, Price, Stock) VALUES
('Wireless Mouse', 600.00, 50),
('Mechanical Keyboard', 2500.00, 20),
('HDMI Cable', 400.00, 100),
('Gaming Headset', 1800.00, 15),
('USB Flash Drive', 350.00, 0); -- आउट ऑफ स्टॉक सैंपल

-- सभी प्रोडक्ट्स को Price के घटते क्रम (Descending Order) में देखना
SELECT * FROM Products 
ORDER BY Price DESC;

-- किसी खास प्रोडक्ट (उदा. ProductID = 1) की कीमत अपडेट करना
UPDATE Products 
SET Price = 650.00 
WHERE ProductID = 1;

-- आउट ऑफ स्टॉक (Stock = 0) प्रोडक्ट्स को डिलीट करना
DELETE FROM Products 
WHERE Stock = 0;

-- ₹500 से ₹2000 के बीच की कीमत वाले प्रोडक्ट्स देखना
SELECT * FROM Products 
WHERE Price BETWEEN 500 AND 2000;

-- MAX() और MIN() का उपयोग करके सबसे महंगा और सबसे सस्ता प्रोडक्ट देखना
SELECT * FROM Products 
WHERE Price = (SELECT MAX(Price) FROM Products)
   OR Price = (SELECT MIN(Price) FROM Products);


-- ================================================
-- 4. ORDERDETAILS TABLE QUERIES & DATA INSERTION
-- ================================================

-- कम से कम 5 सैंपल रिकॉर्ड्स इन्सर्ट करना
INSERT INTO OrderDetails (OrderID, ProductID, Quantity, SubTotal) VALUES
(1, 1, 2, 1300.00),
(1, 3, 1, 400.00),
(2, 2, 1, 2500.00),
(4, 4, 1, 1800.00),
(5, 1, 1, 650.00);

-- किसी खास ऑर्डर (उदा. OrderID = 1) की पूरी डिटेल्स देखना
SELECT * FROM OrderDetails 
WHERE OrderID = 1;

-- SUM() का उपयोग करके सभी ऑर्डर्स से कुल रेवेन्यू (Total Revenue) निकालना
SELECT SUM(SubTotal) AS TotalRevenue 
FROM OrderDetails;

-- सबसे ज़्यादा बिकने वाले टॉप 3 प्रोडक्ट्स देखना
SELECT ProductID, SUM(Quantity) AS TotalQuantityOrdered 
FROM OrderDetails 
GROUP BY ProductID 
ORDER BY TotalQuantityOrdered DESC 
LIMIT 3;

-- COUNT() का उपयोग करके देखना कि कोई खास प्रोडक्ट (उदा. ProductID = 1) कितनी बार बिका है
SELECT COUNT(*) AS TimesSold 
FROM OrderDetails 
WHERE ProductID = 1;
