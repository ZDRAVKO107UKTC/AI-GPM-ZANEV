-- Заявка за получаване на всички записи от таблицата kindergarden_info
SELECT * FROM kindergarden_info;

-- Заявка за получаване на запис по конкретен id
SELECT * FROM kindergarden_info WHERE id = 1;

-- Заявка за добавяне на нов запис в таблицата contact_info
INSERT INTO contact_info (name, email, message) VALUES ('Петър Петров', 'petar.petrov@example.com', 'Здравствуйте! Моля, свържете се с мен за справки.');

-- Заявка за обновяване на запис в таблицата kindergarden_info
UPDATE kindergarden_info SET title = 'Нова заглавие' WHERE id = 1;

-- Заявка за изтриване на запис от таблицата contact_info
DELETE FROM contact_info WHERE id = 1;
