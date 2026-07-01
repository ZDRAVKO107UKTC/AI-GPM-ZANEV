# Автентикация и контрол на достъпа

## Цел:
Да се реализира система за автентикация и контрол на достъпа в уебсайта "What to do in a kindergarden", за да осигурим сигурността на потребителското използване.

## Участници:
- **Администратор (Admin)**
  - Добавяне, редактиране и изтриване на съдържание
  - Управление на потребители
  - Мениджмънт на роли и права

- **Потребител (User)**
  - Просмотр на информацията за детския сад
  - Изпращане на заявки за посещение
  - Преглед на календара на събитията
  - Достъп до галерията с фотографии

## Структура на системата:

### Роли и права:
1. **Администратор (Admin)**
   - Всички функционалности за потребителите
   - Управление на съдържанието
   - Добавяне, редактиране и изтриване на потребителски акаунти

2. **Потребител (User)**
   - Просмотр на информацията за детския сад
   - Изпращане на заявки за посещение
   - Преглед на календара на събитията
   - Достъп до галерията с фотографии

### Структура на таблиците:

1. **Потребители (Users)**
   ```sql
   CREATE TABLE users (
       id INT AUTO_INCREMENT PRIMARY KEY,
       username VARCHAR(255) NOT NULL UNIQUE,
       password VARCHAR(255) NOT NULL,
       email VARCHAR(255) NOT NULL UNIQUE,
       role ENUM('Admin', 'User') DEFAULT 'User',
       created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
   );
   ```

2. **Роли (Roles)**
   ```sql
   CREATE TABLE roles (
       id INT AUTO_INCREMENT PRIMARY KEY,
       name VARCHAR(50) NOT NULL UNIQUE,
       description TEXT
   );
   ```

3. **Права (Permissions)**
   ```sql
   CREATE TABLE permissions (
       id INT AUTO_INCREMENT PRIMARY KEY,
       role_id INT,
       permission_name VARCHAR(255) NOT NULL,
       FOREIGN KEY (role_id) REFERENCES roles(id)
   );
   ```

### Функционалности:

1. **Регистрация на потребител**
   - Потребителят въвежда данни за си регистрация
   - Системата генерира уникален username и парола или изисква потребителските да ги въведат

2. **Вход в системата**
   - Потребителят въвежда username и парола
   - Системата проверява дали данните са коректни и ако да, устанавлива връзка за потребителския акаунт

3. **Изход от системата**
   - Потребителят кликира бутона за изход
   - Системата прекратява връзката с потребителския акаунт

4. **Промяна на парола**
   - Администратор или потребител може да промени паролата си
   - Системата проверява текущата парола и изисква новата парола да отговаря на зададените правила

5. **Управление на роли и права**
   - Администратор може да добавя, редактира и изтрива роли
   - Администратор може да присвоява роли на потребителите

## Пример за реализация на функционалността:

### Регистрация на потребител

```php
<?php
// Форма за регистрация на потребител
if ($_SERVER['REQUEST_METHOD'] == 'POST') {
    $username = $_POST['username'];
    $password = password_hash($_POST['password'], PASSWORD_DEFAULT);
    $email = $_POST['email'];

    // Проверка дали потребителят вече съществува
    $stmt = $pdo->prepare("SELECT * FROM users WHERE username = ?");
    $stmt->execute([$username]);
    if ($stmt->rowCount() > 0) {
        echo "Потребител с този username вече съществува!";
    } else {
        // Добавяне на потребител в базата данни
        $stmt = $pdo->prepare("INSERT INTO users (username, password, email) VALUES (?, ?, ?)");
        $stmt->execute([$username, $password, $email]);
        echo "Регистрация успешно завършена!";
    }
}
?>

<form method="post">
    <input type="text" name="username" placeholder="Username" required>
    <input type="password" name="password" placeholder="Password" required>
    <input type="email" name="email" placeholder="Email" required>
    <button type="submit">Регистрация</button>
</form>
```

### Вход в системата

```php
<?php
// Форма за вход в системата
if ($_SERVER['REQUEST_METHOD'] == 'POST') {
    $username = $_POST['username'];
    $password = $_POST['password'];

    // Проверка дали потребителът съществува и паролата е правилна
    $stmt = $pdo->prepare("SELECT * FROM users WHERE username = ?");
    $stmt->execute([$username]);
    $user = $stmt->fetch();

    if ($user && password_verify($password, $user['password'])) {
        session_start();
        $_SESSION['user_id'] = $user['id'];
        $_SESSION['role'] = $user['role'];
        header('Location: dashboard.php');
        exit;
    } else {
        echo "Невалиден username или парола!";
    }
}
?>

<form method="post">
    <input type="text" name="username" placeholder="Username" required>
    <input type="password" name="password" placeholder="Password" required>
    <button type="submit">Вход</button>
</form>
```

### Изход от системата

```php
<?php
// Изход от системата
session_start();
if (isset($_SESSION['user_id'])) {
    session_unset();
    session_destroy();
    header('Location: login.php');
    exit;
} else {
    echo "Не сте възможен да излезете, защото не сте вписан.";
}
?>
```

### Промяна на парола

```php
<?php
// Форма за промяна на парола
if ($_SERVER['REQUEST_METHOD'] == 'POST') {
    $current_password = $_POST['current_password'];
    $new_password = password_hash($_POST['new_password'], PASSWORD_DEFAULT);

    // Проверка дали текущата парола е правилна
    $stmt = $pdo->prepare("SELECT * FROM users WHERE id = ?");
    $stmt->execute([$_SESSION['user_id']]);
    $user = $stmt->fetch();

    if ($user && password_verify($current_password, $user['password'])) {
        // Промяна на паролата
        $stmt = $pdo->prepare("UPDATE users SET password = ? WHERE id = ?");
        $stmt->execute([$new_password, $_SESSION['user_id']]);
        echo "Паролата е успешно променена!";
    } else {
        echo "Невалидна текуща парола!";
    }
}
?>

<form method="post">
    <input type="password" name="current_password" placeholder="Current Password" required>
    <input type="password" name="new_password" placeholder="New Password" required>
    <button type="submit">Промяна на Парола</button>
</form>
```

### Управление на роли и права

```php
<?php
// Форма за добавяне на нова роля
if ($_SERVER['REQUEST_METHOD'] == 'POST') {
    $role_name = $_POST['role_name'];
    $description = $_POST['description'];

    // Добавяне на нова роля в базата данни
    $stmt = $pdo->prepare("INSERT INTO roles (name, description) VALUES (?, ?)");
    $stmt->execute([$role_name, $description]);
    echo "Ролята е успешно добавена!";
}
?>

<form method="post">
    <input type="text" name="role_name" placeholder="Role Name" required>
    <textarea name="description" placeholder="Description"></textarea>
    <button type="submit">Добавяне на Роля</button>
</form>

<!-- Форма за присвояване на роля на потребител -->
<form method="post">
    <select name="user_id">
        <?php
        $stmt = $pdo->query("SELECT * FROM users");
        while ($user = $stmt->fetch()) {
            echo "<option value='" . $user['id'] . "'>" . $user['username'] . "</option>";
        }
        ?>
    </select>
    <select name="role_id">
        <?php
        $stmt = $pdo->query("SELECT * FROM roles");
        while ($role = $stmt->fetch()) {
            echo "<option value='" . $role['id'] . "'>" . $role['name'] . "</option>";
        }
        ?>
    </select>
    <button type="submit">Присвояване на Роля</button>
</form>
```

## Заключение:
Системата за автентикация и контрол на достъпа в уебсайта "What to do in a kindergarden" е реализирана с основни функционалности като регистрация, вход, изход, промяна на парола и управление на роли и права. С тази система можем да осигурим сигурността на потребителското използване на уебсайта и да контролираме достъпът до различни функционалности в зависимост от ролите на потребителя.
