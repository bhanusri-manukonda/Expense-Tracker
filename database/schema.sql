-- Reference MySQL schema (Django migrations create the real tables)
CREATE TABLE account (id INT AUTO_INCREMENT PRIMARY KEY, user_id INT NOT NULL, name VARCHAR(60), type VARCHAR(10), opening_balance DECIMAL(12,2) DEFAULT 0);
CREATE TABLE category (id INT AUTO_INCREMENT PRIMARY KEY, user_id INT NOT NULL, name VARCHAR(50), UNIQUE(user_id,name));
CREATE TABLE txn (id INT AUTO_INCREMENT PRIMARY KEY, user_id INT NOT NULL, kind ENUM('income','expense','transfer'),
  amount DECIMAL(12,2) CHECK (amount>0), date DATE, account_id INT, to_account_id INT NULL, category_id INT NULL, merchant VARCHAR(100), note VARCHAR(200),
  INDEX(user_id,date));
-- Monthly expense per category for one user (transfers excluded)
SELECT DATE_FORMAT(date,'%Y-%m') m, category_id, SUM(amount) FROM txn WHERE user_id=1 AND kind='expense' GROUP BY m, category_id;
