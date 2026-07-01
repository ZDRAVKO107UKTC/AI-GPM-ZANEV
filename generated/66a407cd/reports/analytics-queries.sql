-- 1. Брой активни потребители за период (например, месец)
SELECT COUNT(DISTINCT email) AS active_users
FROM contacts
WHERE contact_date BETWEEN '2023-01-01' AND '2023-01-31';

-- 2. Най-търсено съдържание в блога за период (например, месец)
SELECT title AS most_searched_post
FROM blog_posts
WHERE publish_date BETWEEN '2023-01-01' AND '2023-01-31'
ORDER BY (SELECT COUNT(*) FROM blog_comments WHERE post_id = blog_posts.id) DESC
LIMIT 1;

-- 3. Обобщение на записки за записване на дете за период (например, месец)
SELECT 
    YEAR(query_date) AS year,
    MONTH(query_date) AS month,
    COUNT(*) AS total_enquiries
FROM enrollment_queries
WHERE query_date BETWEEN '2023-01-01' AND '2023-01-31'
GROUP BY year, month
ORDER BY year, month;

-- 4. Средно време за обработка на запитки за записване на дете (например, месец)
SELECT 
    AVG(DATEDIFF(CURDATE(), query_date)) AS avg_processing_time_days
FROM enrollment_queries
WHERE is_processed = TRUE AND query_date BETWEEN '2023-01-01' AND '2023-01-31';

-- 5. Топ 5 изображения в галерията с най-много коментари (например, месец)
SELECT g.title AS image_title, COUNT(bc.id) AS comment_count
FROM gallery g
LEFT JOIN blog_comments bc ON g.id = bc.post_id AND bc.post_id IS NOT NULL
WHERE g.upload_date BETWEEN '2023-01-01' AND '2023-01-31'
GROUP BY g.title
ORDER BY comment_count DESC
LIMIT 5;
