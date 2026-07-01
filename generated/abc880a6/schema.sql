CREATE DATABASE kindergarden_website;

USE kindergarden_website;

-- Таблица за информацията на детския сад
CREATE TABLE kindergarten (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    address VARCHAR(255) NOT NULL,
    phone VARCHAR(15),
    email VARCHAR(100),
    description TEXT
);

-- Таблица за дейностите и учебни акации
CREATE TABLE activities (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    age_group VARCHAR(50),
    description TEXT,
    date DATE,
    time TIME,
    location VARCHAR(255)
);

-- Таблица за правила и регламенти
CREATE TABLE rules (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    content TEXT
);

-- Таблица за контактна информация
CREATE TABLE contact_info (
    id INT AUTO_INCREMENT PRIMARY KEY,
    phone VARCHAR(15),
    email VARCHAR(100),
    address VARCHAR(255)
);

-- Таблица за заявки за посещение
CREATE TABLE visit_requests (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(100) NOT NULL,
    phone VARCHAR(15),
    message TEXT,
    date_time DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Таблица за календар на събития
CREATE TABLE event_calendar (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    date DATE,
    time TIME,
    location VARCHAR(255)
);

-- Таблица за галерия с фотографии
CREATE TABLE gallery (
    id INT AUTO_INCREMENT PRIMARY KEY,
    image_url VARCHAR(255) NOT NULL,
    caption TEXT,
    uploaded_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Индекси
CREATE INDEX idx_activity_age_group ON activities(age_group);
CREATE INDEX idx_event_date ON event_calendar(date);
CREATE INDEX idx_gallery_caption ON gallery(caption);
