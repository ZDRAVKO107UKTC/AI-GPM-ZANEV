-- Запитка за всички услуги
SELECT * FROM services;

-- Запитка за всички снимки от галерията
SELECT * FROM gallery;

-- Запитка за последната новина в блога
SELECT * FROM blog_posts ORDER BY published_date DESC LIMIT 1;

-- Запитка за всички коментари към последната новина
SELECT * FROM blog_comments WHERE post_id = (SELECT id FROM blog_posts ORDER BY published_date DESC LIMIT 1);

-- Запитка за всички запитки на родителите
SELECT * FROM inquiry_forms;

-- Запитка за всички детета на родителя с ID 1
SELECT * FROM children WHERE parent_id = 1;
