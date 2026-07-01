SELECT * FROM products;
SELECT * FROM products WHERE user_id = ?;
INSERT INTO products (user_id, name, description, price, image) VALUES (?, ?, ?, ?, ?);
DELETE FROM products WHERE id = ?;
