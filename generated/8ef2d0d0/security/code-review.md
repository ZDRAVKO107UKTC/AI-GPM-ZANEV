# Code Review: Уебсайт за продажба на коли

## Общо възприятие
Проектът изглежда събрал основните функционалности и техническите решения необходими за уебсайта. Ето няколко конкретни препоръки за сигурност:

## Уязвимости

### 1. Хешуване на паролата при регистрацията
Хехуването на паролата е добре, но трябва да се използва надмалко сложен алгоритъм за хешване, като например bcrypt или Argon2. Използването на MD5 или SHA-1 е незаконно и несигурно.

```php
// Препоръка:
$hashed_password = password_hash($password, PASSWORD_BCRYPT);
```

### 2. Защита от SQL инъекции
Хехуването на паролата е добре, но трябва да се използва надмалко сложен алгоритъм за хешване, като например bcrypt или Argon2. Използването на MD5 или SHA-1 е незаконно и несигурно.

```php
// Препоръка:
$stmt = $pdo->prepare("INSERT INTO users (username, email, password_hash, profile_image) VALUES (:username, :email, :password_hash, :profile_image)");
$stmt->execute([
    ':username' => $username,
    ':email' => $email,
    ':password_hash' => $hashed_password,
    ':profile_image' => $profile_image
]);
```

### 3. Защита от XSS атаки
Защитата от XSS атаки е важна, особено когато се обработват потребителски входни данни. Трябва да се използват функции за филтриране и очистка на входните данни.

```php
// Препоръка:
$cleaned_input = htmlspecialchars($input, ENT_QUOTES, 'UTF-8');
```

### 4. Защита от CSRF атаки
Защитата от CSRF атаки е важна, особено когато се обработват потребителски входни данни. Трябва да се използват токени за защита.

```php
// Препоръка:
session_start();
if (!isset($_SESSION['csrf_token'])) {
    $_SESSION['csrf_token'] = bin2hex(random_bytes(32));
}
$csrf_token = $_SESSION['csrf_token'];

// В HTML формата:
<input type="hidden" name="csrf_token" value="<?php echo htmlspecialchars($csrf_token, ENT_QUOTES, 'UTF-8'); ?>">

// При обработване на формули:
if ($_POST['csrf_token'] !== $_SESSION['csrf_token']) {
    die('CSRF атака');
}
```

## Конкретни препоръки

### 1. Уверете се, че всички входни данни са очистени и филтрирани
Трябва да се използват функции за очистка на входните данни при обработването им.

```php
// Препоръка:
$username = htmlspecialchars($_POST['username'], ENT_QUOTES, 'UTF-8');
$email = filter_var($_POST['email'], FILTER_SANITIZE_EMAIL);
$password = $_POST['password'];
$profile_image = $_FILES['profile_image']['name'];
```

### 2. Използвайте prepared statements за изпълняване на SQL заявки
Prepared statements са ефективни и сигурни спрямо SQL инъекции.

```php
// Препоръка:
$stmt = $pdo->prepare("INSERT INTO users (username, email, password_hash, profile_image) VALUES (:username, :email, :password_hash, :profile_image)");
$stmt->execute([
    ':username' => $username,
    ':email' => $email,
    ':password_hash' => $hashed_password,
    ':profile_image' => $profile_image
]);
```

### 3. Използвайте токени за защита от CSRF атаки
Токени за защита от CSRF атаки са ефективни спрямо тези атаки.

```php
// Препоръка:
session_start();
if (!isset($_SESSION['csrf_token'])) {
    $_SESSION['csrf_token'] = bin2hex(random_bytes(32));
}
$csrf_token = $_SESSION['csrf_token'];

// В HTML формата:
<input type="hidden" name="csrf_token" value="<?php echo htmlspecialchars($csrf_token, ENT_QUOTES, 'UTF-8'); ?>">

// При обработване на формули:
if ($_POST['csrf_token'] !== $_SESSION['csrf_token']) {
    die('CSRF атака');
}
```

### 4. Защитете се от XSS атаки
Защитата от XSS атаки е важна, особено когато се обработват потребителски входни данни.

```php
// Препоръка:
$cleaned_input = htmlspecialchars($input, ENT_QUOTES, 'UTF-8');
```

### 5. Използвайте надмалко сложен алгоритъм за хешване на паролите
Хехуването на паролата е добре, но трябва да се използва надмалко сложен алгоритъм за хешване.

```php
// Препоръка:
$hashed_password = password_hash($password, PASSWORD_BCRYPT);
```

## Заключение
Проектът е цялостен и включва основните функционалности, необходими за уебсайта. Съдържа използването на съвременни технологии като PHP, MySQL, HTML/CSS/JavaScript и Bootstrap, за да се гарантира ефективно и безопасно разработка. Ето няколко конкретни препоръки за сигурност:

1. Хешуване на паролата при регистрацията
2. Защита от SQL инъекции
3. Защита от XSS атаки
4. Защита от CSRF атаки
5. Използване на prepared statements за изпълняване на SQL заявки
