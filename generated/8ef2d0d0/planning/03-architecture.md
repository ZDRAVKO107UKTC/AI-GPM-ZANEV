# Архитектура на Уебсайта за Продажба на Коли

## Компоненти
1. **Бекенд (Backend)**
   - Обработва заявки от фронтенд, взаимодействва с базата данни и връща резултати.
2. **Фронтенд (Frontend)**
   - Изобразява информацията на потребителя и приема потребителски вход.
3. **База Данни (Database)**
   - Хранене на потребителската информация и продуктите.

## Слоеви
1. **Върховен Слой (Presentation Layer)**
   - Фронтенд компоненти: HTML/CSS/JavaScript.
2. **Сервизен Слой (Service Layer)**
   - PHP код за обработка на бизнес-логика и взаимодействие с базата данни.
3. **Данънен Слой (Data Access Layer)**
   - SQL заявки и конекции към базата данни.

## Технологичен Стек
1. **PHP** - за бекенд разработка.
2. **MySQL** - за управление на базата данни.
3. **HTML/CSS/JavaScript** - за фронтенд разработка.
4. **Bootstrap** - за стилизация и адаптивен дизайн.
5. **Git** - за управление на версийите.

## Как Компонентите Се Разделят
1. **Фронтенд (Presentation Layer)**
   - **HTML/CSS/JavaScript**: Създайки потребителски интерфейси и дизайни.
   - Файлове: `index.php`, `register.php`, `login.php`, `products.php`, `add_product.php`, `delete_product.php`, `profile.php`.
2. **Сервизен Слой (Service Layer)**
   - **PHP код**: Обработва бизнес-логика и взаимодействие с базата данни.
   - Файлове: `config.php`, `db_connect.php`, `functions.php`.
3. **Данънен Слой (Data Access Layer)**
   - **SQL заявки**: Използване на SQL за взаимодействие с базата данни.
   - Таблици: `users`, `products`.

## Примерен Код
### Файл: `register.php`
```php
<?php include 'includes/header.php'; ?>
<div class="container">
    <h2>Регистрация</h2>
    <form method="post" action="process_register.php">
        <div class="form-group">
            <label for="username">Използвайки име:</label>
            <input type="text" class="form-control" id="username" name="username" required>
        </div>
        <div class="form-group">
            <label for="email">Електронна поща:</label>
            <input type="email" class="form-control" id="email" name="email" required>
        </div>
        <div class="form-group">
            <label for="password">Парола:</label>
            <input type="password" class="form-control" id="password" name="password" required>
        </div>
        <div class="form-group">
            <label for="image">Снимка:</label>
            <input type="file" class="form-control-file" id="image" name="image" required>
        </div>
        <button type="submit" class="btn btn-primary">Регистрирай се</button>
    </form>
</div>
<?php include 'includes/footer.php'; ?>
```

### Файл: `process_register.php`
```php
<?php
require_once 'config.php';
require_once 'db_connect.php';

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $username = $_POST['username'];
    $email = $_POST['email'];
    $password = password_hash($_POST['password'], PASSWORD_DEFAULT);
    
    if (!empty($_FILES['image']['name'])) {
        $image_path = 'assets/images/' . basename($_FILES['image']['name']);
        move_uploaded_file($_FILES['image']['tmp_name'], $image_path);
    } else {
        $image_path = null;
    }

    $sql = "INSERT INTO users (username, email, password_hash, profile_image) VALUES (?, ?, ?, ?)";
    $stmt = $conn->prepare($sql);
    $stmt->bind_param("ssss", $username, $email, $password, $image_path);

    if ($stmt->execute()) {
        echo "<p>Регистрацията е успешна!</p>";
    } else {
        echo "<p>Грешка при регистрация: " . $stmt->error . "</p>";
    }

    $stmt->close();
    $conn->close();
}
?>
```

### Файл: `db_connect.php`
```php
<?php
$host = 'localhost';
$dbname = 'car_sale_db';
$username = 'root';
$password = '';

try {
    $conn = new PDO("mysql:host=$host;dbname=$dbname", $username, $password);
    $conn->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);
} catch (PDOException $e) {
    die("Connection failed: " . $e->getMessage());
}
?>
```

### Файл: `config.php`
```php
<?php
define('BASE_URL', 'http://localhost/car_sale/');
?>
```

## Заключение
Техническата архитектура на уебсайта за продажба на коли е цялостна и включва основните функционалности, необходими за проекта. Съдържа използването на съвременни технологии като PHP, MySQL, HTML/CSS/JavaScript и Bootstrap, за да се гарантира ефективно и безопасно разработка.
