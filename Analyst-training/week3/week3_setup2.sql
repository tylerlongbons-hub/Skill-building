CREATE TABLE bs_balances (balance_id INT PRIMARY KEY, as_of DATE, section VARCHAR(20), account VARCHAR(30), amount DECIMAL(10,2));
INSERT INTO bs_balances VALUES
(1,'2026-10-31','Asset','Cash',8000),(2,'2026-10-31','Asset','Accounts receivable',5000),
(3,'2026-10-31','Asset','Inventory',6000),(4,'2026-10-31','Asset','Equipment',21000),
(5,'2026-10-31','Liability','Accounts payable',4000),(6,'2026-10-31','Liability','Loan payable',12000),
(7,'2026-10-31','Equity','Common stock',20000),(8,'2026-10-31','Equity','Retained earnings',4000),
(9,'2026-11-30','Asset','Cash',9100),(10,'2026-11-30','Asset','Accounts receivable',6200),
(11,'2026-11-30','Asset','Inventory',5500),(12,'2026-11-30','Asset','Equipment',20500),
(13,'2026-11-30','Liability','Accounts payable',4700),(14,'2026-11-30','Liability','Loan payable',11000),
(15,'2026-11-30','Equity','Common stock',20000),(16,'2026-11-30','Equity','Retained earnings',5600);