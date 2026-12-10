-- Run once after initialization to add sample expenses.
USE expense_tracker;
START TRANSACTION;

-- Add a category, then use its ID for both food expenses.
INSERT INTO categories (name) VALUES ('Food');
SET @food_id = LAST_INSERT_ID();
INSERT INTO expenses (spent_on, category_id, amount, note)
VALUES ('2026-12-01', @food_id, 12.50, 'Lunch'),
       ('2026-12-03', @food_id, 5.25, 'Coffee');

-- Add a second category and an expense for testing the category filter.
INSERT INTO categories (name) VALUES ('Travel');
SET @travel_id = LAST_INSERT_ID();
INSERT INTO expenses (spent_on, category_id, amount, note)
VALUES ('2026-12-02', @travel_id, 8.00, 'Bus fare');

COMMIT;
