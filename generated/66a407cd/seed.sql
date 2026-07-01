-- Таблица за информация на родителите
CREATE TABLE parents (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    phone VARCHAR(10),
    address TEXT
);

-- Таблица за информация на учениците
CREATE TABLE children (
    id INT AUTO_INCREMENT PRIMARY KEY,
    parent_id INT,
    name VARCHAR(255) NOT NULL,
    date_of_birth DATE,
    gender ENUM('Male', 'Female'),
    FOREIGN KEY (parent_id) REFERENCES parents(id)
);

-- Таблица за услуги
CREATE TABLE services (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    image_url VARCHAR(255)
);

-- Таблица за галерия снимки
CREATE TABLE gallery (
    id INT AUTO_INCREMENT PRIMARY KEY,
    service_id INT,
    image_url VARCHAR(255),
    caption TEXT,
    FOREIGN KEY (service_id) REFERENCES services(id)
);

-- Таблица за блог статии
CREATE TABLE blog_posts (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    content TEXT,
    published_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    image_url VARCHAR(255),
    author_id INT,
    FOREIGN KEY (author_id) REFERENCES parents(id)
);

-- Таблица за коментари в блога
CREATE TABLE blog_comments (
    id INT AUTO_INCREMENT PRIMARY KEY,
    post_id INT,
    parent_id INT,
    content TEXT,
    comment_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (post_id) REFERENCES blog_posts(id),
    FOREIGN KEY (parent_id) REFERENCES parents(id)
);

-- Таблица за форми за запитки
CREATE TABLE inquiry_forms (
    id INT AUTO_INCREMENT PRIMARY KEY,
    parent_id INT,
    child_id INT,
    service_id INT,
    message TEXT,
    submitted_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    status ENUM('Pending', 'Approved', 'Rejected') DEFAULT 'Pending',
    FOREIGN KEY (parent_id) REFERENCES parents(id),
    FOREIGN KEY (child_id) REFERENCES children(id),
    FOREIGN KEY (service_id) REFERENCES services(id)
);

-- Вставяне на примерни данни
INSERT INTO parents (name, email, phone, address) VALUES 
('Иван Иванов', 'ivan.ivanov@example.com', '0881234567', 'ул. Св. Николаев 1'),
('Мария Петрова', 'maria.petrova@example.com', '0891234567', 'ул. Велико Търново 2');

INSERT INTO children (parent_id, name, date_of_birth, gender) VALUES 
(1, 'Димитър Иванов', '2010-05-15', 'Male'),
(2, 'Елена Петрова', '2011-08-20', 'Female');

INSERT INTO services (title, description, image_url) VALUES 
('Редовни класове', 'Услуга за редовно обучение на децата.', 'service_1.jpg'),
('Индивидуално обучение', 'Услуга за индивидуално обучение в зависимост от нужди и интереси на ученика.', 'service_2.jpg');

INSERT INTO gallery (service_id, image_url, caption) VALUES 
(1, 'gallery_1.jpg', 'Снимка от редовни класове'),
(1, 'gallery_2.jpg', 'Детето в класа'),
(2, 'gallery_3.jpg', 'Индивидуално обучение');

INSERT INTO blog_posts (title, content, image_url, author_id) VALUES 
('Последни новини за градината', 'Моля, проверете нашия блог за последните актуализации и информация за градината.', 'blog_post_1.jpg', 1),
('Как да ви помогнем с запитките', 'Ако имаш въпроси или желанието да записаш детето си, моля, използвай формата по-долу.', 'blog_post_2.jpg', 2);

INSERT INTO blog_comments (post_id, parent_id, content) VALUES 
(1, 1, 'Благодаря за информацията!'),
(2, 2, 'Моля, дайте ми повече детайли за запитките.');
