#!/usr/bin/env bash

# Pass the connection options to the MySQL command.
mysql "$@" <<'SQL'
CREATE DATABASE IF NOT EXISTS expense_tracker CHARACTER SET utf8mb4;
USE expense_tracker;

CREATE TABLE IF NOT EXISTS categories (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name TEXT NOT NULL
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS expenses (
    id INT AUTO_INCREMENT PRIMARY KEY,
    spent_on DATE NOT NULL,
    category_id INT NOT NULL,
    amount DECIMAL(30, 2) NOT NULL,
    note LONGTEXT NOT NULL,
    FOREIGN KEY (category_id) REFERENCES categories(id)
) ENGINE=InnoDB;
SQL
