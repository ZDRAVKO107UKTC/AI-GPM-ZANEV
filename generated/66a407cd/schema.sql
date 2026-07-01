-- Таблица за информация за градината
CREATE TABLE kindergarten (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL COMMENT 'Името на градината',
    address VARCHAR(255) NOT NULL COMMENT 'Адресът на градината',
    phone VARCHAR(15) COMMENT 'Телефонният номер на градината',
    email VARCHAR(255) COMMENT 'Електронната поща на градината'
);

-- Таблица за услуги
CREATE TABLE services (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL COMMENT 'Название на услугата',
    description TEXT COMMENT 'Описание на услугата',
    image_url VARCHAR(255) COMMENT 'URL на снимка'
);

-- Таблица за галерия снимки
CREATE TABLE gallery (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) COMMENT 'Название на снимката',
    description TEXT COMMENT 'Описание на снимката',
    image_url VARCHAR(255) COMMENT 'URL на снимката',
    upload_date DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT 'Дата на качване'
);

-- Таблица за блог статии
CREATE TABLE blog_posts (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL COMMENT 'Название на поста',
    content TEXT NOT NULL COMMENT 'Съдържание на поста',
    author_name VARCHAR(100) COMMENT 'Име на автора',
    publish_date DATETIME COMMENT 'Дата на публикация',
    is_published BOOLEAN DEFAULT FALSE COMMENT 'Дали е публикуван'
);

-- Таблица за коментари в блога
CREATE TABLE blog_comments (
    id INT AUTO_INCREMENT PRIMARY KEY,
    post_id INT,
    user_name VARCHAR(100) NOT NULL COMMENT 'Име на потребител',
    comment_text TEXT NOT NULL COMMENT 'Текст на коментара',
    comment_date DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT 'Дата на коментар',
    FOREIGN KEY (post_id) REFERENCES blog_posts(id)
);

-- Таблица за контакти
CREATE TABLE contacts (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL COMMENT 'Име на потребител',
    email VARCHAR(255) NOT NULL COMMENT 'Електронна поща на потребител',
    message TEXT NOT NULL COMMENT 'Съобщение на потребител',
    contact_date DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT 'Дата на контакт'
);

-- Таблица за запитки за записване на дете
CREATE TABLE enrollment_queries (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL COMMENT 'Име на родител',
    email VARCHAR(255) NOT NULL COMMENT 'Електронна поща на родител',
    phone VARCHAR(15) COMMENT 'Телефонен номер на родител',
    message TEXT NOT NULL COMMENT 'Съобщение на родител',
    query_date DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT 'Дата на запитка',
    is_processed BOOLEAN DEFAULT FALSE COMMENT 'Дали е обработена'
);

-- Индексиране
CREATE INDEX idx_blog_posts_title ON blog_posts(title);
CREATE INDEX idx_gallery_image_url ON gallery(image_url);
CREATE INDEX idx_contacts_email ON contacts(email);
CREATE INDEX idx_enrollment_queries_email ON enrollment_queries(email);
