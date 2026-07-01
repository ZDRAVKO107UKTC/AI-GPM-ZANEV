-- Създаване на таблицата за информацията за детския сад
CREATE TABLE kindergarden_info (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    content TEXT NOT NULL,
    image_url VARCHAR(255)
);

-- Вставка на примерни данни за общ преглед на детския сад
INSERT INTO kindergarden_info (title, content, image_url) VALUES 
('Общ преглед', 'В детският сад предлагаме всички необходими услуги за развитие и обучение на вашите деца. Нашата цел е да създадем безопасен и интересен окойсмит за всеки член от семейството.', 'https://example.com/images/kindergarden_overview.jpg');

-- Вставка на примерни данни за дейности и учебни акации
INSERT INTO kindergarden_info (title, content, image_url) VALUES 
('Дейности и учебни акации', 'В нашия детски сад предлагаме разнообразни дейности и учебни акации за всички възрастни групи. Опитваме се да подобстват на интересите и нуждите на вашите деца.', 'https://example.com/images/kindergarden_activities.jpg');

-- Вставка на примерни данни за правила и регламенти
INSERT INTO kindergarden_info (title, content, image_url) VALUES 
('Правила и регламенти', 'В нашия детски сад има строги правила и регламенти за сигурността и благополучето на всички деца. Моля, ознакомете се с тях преди да влезете.', 'https://example.com/images/kindergarden_rules.jpg');

-- Създаване на таблицата за контактна информация
CREATE TABLE contact_info (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) NOT NULL,
    message TEXT NOT NULL
);

-- Вставка на примерни данни за контактна информация
INSERT INTO contact_info (name, email, message) VALUES 
('Иван Иванов', 'ivan.ivanov@example.com', 'Здравствуйте! Моля, свържете се с мен за повече информация.');
