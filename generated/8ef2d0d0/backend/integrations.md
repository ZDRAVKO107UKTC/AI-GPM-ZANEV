# Интеграции с външни услуги/данни и конфигуриране

## Външни услуги/данни

В проекта за уебсайта на продажба на коли не се използват специализирани външни услуги или данни. Уебсайта е целият проект и всички функционалности са реализирани само чрез стандартни инструменти за PHP, MySQL, HTML/CSS/JavaScript и Bootstrap.

## Конфигуриране на интеграции

За конфигуриране на проекта не е необходима нищо специално. Всички настройки се правят във файла `config.php`, който е обикновено разположен в кореновата директория на проекта. Този файл съдържа основните конфигурационни параметри за свързването с базата данни и други системни настройки.

### Файл: /project-root/config.php

```php
<?php
// Конфигурация на подключенията към базата данни
define('DB_HOST', 'localhost');
define('DB_NAME', 'car_sale_db');
define('DB_USER', 'root');
define('DB_PASSWORD', '');

// Конфигурационни параметри за хеширане на паролите
define('HASH_ALGORITHM', 'password_hash');
define('HASH_COST', 12);

// Други конфигурационни параметри
define('SITE_URL', 'http://localhost/car_sale/');
?>
```

### Файл: /project-root/db_connect.php

```php
<?php
require_once 'config.php';

try {
    $pdo = new PDO("mysql:host=" . DB_HOST . ";dbname=" . DB_NAME, DB_USER, DB_PASSWORD);
    $pdo->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);
} catch (PDOException $e) {
    die("Connection failed: " . $e->getMessage());
}
?>
```

### Файл: /project-root/functions.php

```php
<?php
function hash_password($password) {
    return password_hash($password, HASH_ALGORITHM, ['cost' => HASH_COST]);
}

function verify_password($password, $hash) {
    return password_verify($password, $hash);
}
?>
```

## Безопасност

За да се осигурите сигурността на проекта, е необходимо да използвате стандартни функции за хеширане и верификация на паролите. Тези функции са предоставени от PHP и гарантират сигурно хеширане на паролите при регистрацията.

### Хеширане на паролата при регистрацията

```php
if ($_SERVER['REQUEST_METHOD'] == 'POST') {
    $username = $_POST['username'];
    $email = $_POST['email'];
    $password = $_POST['password'];

    $hashed_password = hash_password($password);

    // Записване на данните в базата данни
}
```

### Верификация на паролата при логин

```php
if ($_SERVER['REQUEST_METHOD'] == 'POST') {
    $username = $_POST['username'];
    $password = $_POST['password'];

    // Проверка на потребителското име и хешираната парола
}
```

## Изглед и адаптивен дизайн

За да се осигурите адаптивен дизайн, е необходимо да използвате Bootstrap или друг фреймворк за стилизация. В проекта вече е интегриран Bootstrap чрез файла `index.php`.

### Файл: /project-root/index.php

```php
<!DOCTYPE html>
<html lang="bg">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Уебсайт за продажба на коли</title>
    <link rel="stylesheet" href="assets/css/bootstrap.min.css">
</head>
<body>
    <!-- Съдържание на страницата -->

    <script src="assets/js/jquery-3.5.1.min.js"></script>
    <script src="assets/js/bootstrap.bundle.min.js"></script>
</body>
</html>
```

Тези интеграции и конфигурации позволяват проекта да е сигурен, адаптивен и функционален.
