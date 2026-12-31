/*
CREATE TABLE expenses (
    id serial PRIMARY KEY,
    title VARCHAR(50) not null ,
    amount NUMERIC(10 ,2) not NULL CHECK(amount>0),
    category VARCHAR(50) not NULL,
    expense_date DATE NOT NULL
);

INSERT INTO expenses (title , amount , category , expense_date)
VALUES
('Vegetables', 350, 'Food', '2026-12-01'),
('Milk', 120, 'Food', '2026-12-01'),
('Bus Ticket', 50, 'Transport', '2026-12-02'),
('Mobile Recharge', 299, 'Utilities', '2026-12-02'),
('Internet Bill', 799, 'Utilities', '2026-12-03'),
('Paneer', 180, 'Food', '2026-12-03'),
('Movie Ticket', 250, 'Entertainment', '2026-12-04'),
('Auto Rickshaw', 100, 'Transport', '2026-12-05');

*/

SELECT * from expenses;