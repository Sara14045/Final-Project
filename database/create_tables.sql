-- Create the tables in the Expense Tracker database.
USE expense_tracker;

-- Store each category name with its own ID.
CREATE TABLE IF NOT EXISTS categories (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name TEXT NOT NULL
) ENGINE=InnoDB;

-- Link each expense to its category through category_id.
CREATE TABLE IF NOT EXISTS expenses (
    id INT AUTO_INCREMENT PRIMARY KEY,
    spent_on DATE NOT NULL,
    category_id INT NOT NULL,
    amount DECIMAL(30, 2) NOT NULL,
    note LONGTEXT NOT NULL,
    FOREIGN KEY (category_id) REFERENCES categories(id)
) ENGINE=InnoDB;
