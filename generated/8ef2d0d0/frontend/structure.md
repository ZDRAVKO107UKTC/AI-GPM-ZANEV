```markdown
# Семантична HTML структура и markup конвенции за всички страници

## Начална страница (index.php)
```html
<!DOCTYPE html>
<html lang="bg">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Начало</title>
    <link rel="stylesheet" href="assets/css/bootstrap.min.css">
    <?php include 'includes/header.php'; ?>
</head>
<body>
    <div class="container mt-5">
        <h1>Добре дошли в сайта за продажба на коли</h1>
        <p>Вашият единствен място за оценка и приобретение на коли.</p>
        <a href="register.php" class="btn btn-primary">Регистрирай се</a>
        <a href="login.php" class="btn btn-secondary">Вход</a>
    </div>
    <?php include 'includes/footer.php'; ?>
    <script src="assets/js/bootstrap.min.js"></script>
</body>
</html>
```

## Регистрация (register.php)
```html
<!DOCTYPE html>
<html lang="bg">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Регистрирай се</title>
    <link rel="stylesheet" href="assets/css/bootstrap.min.css">
    <?php include 'includes/header.php'; ?>
</head>
<body>
    <div class="container mt-5">
        <h2>Регистрация</h2>
        <form action="register_process.php" method="post" enctype="multipart/form-data">
            <div class="mb-3">
                <label for="username" class="form-label">Потребителско име:</label>
                <input type="text" class="form-control" id="username" name="username" required>
            </div>
            <div class="mb-3">
                <label for="email" class="form-label">Имейл:</label>
                <input type="email" class="form-control" id="email" name="email" required>
            </div>
            <div class="mb-3">
                <label for="password" class="form-label">Парола:</label>
                <input type="password" class="form-control" id="password" name="password" required>
            </div>
            <div class="mb-3">
                <label for="profile_image" class="form-label">Снимка за профил:</label>
                <input type="file" class="form-control" id="profile_image" name="profile_image">
            </div>
            <button type="submit" class="btn btn-primary">Регистрирай се</button>
        </form>
    </div>
    <?php include 'includes/footer.php'; ?>
    <script src="assets/js/bootstrap.min.js"></script>
</body>
</html>
```

## Логин (login.php)
```html
<!DOCTYPE html>
<html lang="bg">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Вход</title>
    <link rel="stylesheet" href="assets/css/bootstrap.min.css">
    <?php include 'includes/header.php'; ?>
</head>
<body>
    <div class="container mt-5">
        <h2>Вход</h2>
        <form action="login_process.php" method="post">
            <div class="mb-3">
                <label for="username" class="form-label">Потребителско име:</label>
                <input type="text" class="form-control" id="username" name="username" required>
            </div>
            <div class="mb-3">
                <label for="password" class="form-label">Парола:</label>
                <input type="password" class="form-control" id="password" name="password" required>
            </div>
            <button type="submit" class="btn btn-primary">Вход</button>
        </form>
    </div>
    <?php include 'includes/footer.php'; ?>
    <script src="assets/js/bootstrap.min.js"></script>
</body>
</html>
```

## Списък с продукти (products.php)
```html
<!DOCTYPE html>
<html lang="bg">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Продукти</title>
    <link rel="stylesheet" href="assets/css/bootstrap.min.css">
    <?php include 'includes/header.php'; ?>
</head>
<body>
    <div class="container mt-5">
        <h2>Списък с продукти</h2>
        <a href="add_product.php" class="btn btn-primary mb-3">Добави продукт</a>
        <table class="table">
            <thead>
                <tr>
                    <th>ID</th>
                    <th>Име</th>
                    <th>Описание</th>
                    <th>Цена</th>
                    <th>Действия</th>
                </tr>
            </thead>
            <tbody>
                <?php
                // Примерен код за извличане на продукти от базата данни
                $products = getProducts();
                foreach ($products as $product) {
                    echo "<tr>";
                    echo "<td>" . $product['id'] . "</td>";
                    echo "<td>" . $product['name'] . "</td>";
                    echo "<td>" . $product['description'] . "</td>";
                    echo "<td>" . $product['price'] . "</td>";
                    echo "<td><a href='edit_product.php?id=" . $product['id'] . "' class='btn btn-warning'>Редактирай</a> <a href='delete_product.php?id=" . $product['id'] . "' class='btn btn-danger'>Изтрий</a></td>";
                    echo "</tr>";
                }
                ?>
            </tbody>
        </table>
    </div>
    <?php include 'includes/footer.php'; ?>
    <script src="assets/js/bootstrap.min.js"></script>
</body>
</html>
```

## Добавяне на продукт (add_product.php)
```html
<!DOCTYPE html>
<html lang="bg">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Добави продукт</title>
    <link rel="stylesheet" href="assets/css/bootstrap.min.css">
    <?php include 'includes/header.php'; ?>
</head>
<body>
    <div class="container mt-5">
        <h2>Добави продукт</h2>
        <form action="add_product_process.php" method="post" enctype="multipart/form-data">
            <div class="mb-3">
                <label for="name" class="form-label">Име:</label>
                <input type="text" class="form-control" id="name" name="name" required>
            </div>
            <div class="mb-3">
                <label for="description" class="form-label">Описание:</label>
                <textarea class="form-control" id="description" name="description" required></textarea>
            </div>
            <div class="mb-3">
                <label for="price" class="form-label">Цена:</label>
                <input type="number" class="form-control" id="price" name="price" step="0.01" required>
            </div>
            <div class="mb-3">
                <label for="image" class="form-label">Снимка:</label>
                <input type="file" class="form-control" id="image" name="image">
            </div>
            <button type="submit" class="btn btn-primary">Добави продукт</button>
        </form>
    </div>
    <?php include 'includes/footer.php'; ?>
    <script src="assets/js/bootstrap.min.js"></script>
</body>
</html>
```

## Редактиране на продукт (edit_product.php)
```html
<!DOCTYPE html>
<html lang="bg">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Редактирай продукт</title>
    <link rel="stylesheet" href="assets/css/bootstrap.min.css">
    <?php include 'includes/header.php'; ?>
</head>
<body>
    <div class="container mt-5">
        <h2>Редактирай продукт</h2>
        <?php
        // Примерен код за извличане на продукта от базата данни
        $product = getProductById($_GET['id']);
        ?>
        <form action="edit_product_process.php" method="post" enctype="multipart/form-data">
            <div class="mb-3">
                <label for="name" class="form-label">Име:</label>
                <input type="text" class="form-control" id="name" name="name" value="<?php echo $product['name']; ?>" required>
            </div>
            <div class="mb-3">
                <label for="description" class="form-label">Описание:</label>
                <textarea class="form-control" id="description" name="description" required><?php echo $product['description']; ?></textarea>
            </div>
            <div class="mb-3">
                <label for="price" class="form-label">Цена:</label>
                <input type="number" class="form-control" id="price" name="price" step="0.01" value="<?php echo $product['price']; ?>" required>
            </div>
            <div class="mb-3">
                <label for="image" class="form-label">Снимка:</label>
                <input type="file" class="form-control" id="image" name="image">
            </div>
            <button type="submit" class="btn btn-primary">Редактирай продукт</button>
        </form>
    </div>
    <?php include 'includes/footer.php'; ?>
    <script src="assets/js/bootstrap.min.js"></script>
</body>
</html>
```

## Изтриване на продукт (delete_product.php)
```html
<!DOCTYPE html>
<html lang="bg">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Изтрий продукт</title>
    <link rel="stylesheet" href="assets/css/bootstrap.min.css">
    <?php include 'includes/header.php'; ?>
</head>
<body>
    <div class="container mt-5">
        <h2>Изтрий продукт</h2>
        <?php
        // Примерен код за извличане на продукта от базата данни
        $product = getProductById($_GET['id']);
        ?>
        <p>Сигурни ли сте, че искате да изтриете продукт с име "<?php echo $product['name']; ?>"?</p>
        <form action="delete_product_process.php" method="post">
            <input type="hidden" name="id" value="<?php echo $product['id']; ?>">
            <button type="submit" class="btn btn-danger">Изтрий продукт</button>
        </form>
    </div>
    <?php include 'includes/footer.php'; ?>
    <script src="assets/js/bootstrap.min.js"></script>
</body>
</html>
```

## Профилна страница (profile.php)
```html
<!DOCTYPE html>
<html lang="bg">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Профил</title>
    <link rel="stylesheet" href="assets/css/bootstrap.min.css">
    <?php include 'includes/header.php'; ?>
</head>
<body>
    <div class="container mt-5">
        <h2>Ваш профил</h2>
        <?php
        // Примерен код за извличане на потребителски данни от базата данни
        $user = getUserById($_SESSION['user_id']);
        ?>
        <div class="card mb-3">
            <img src="<?php echo $user['profile_image']; ?>" class="card-img-top" alt="Profile Image">
            <div class="card-body">
                <h5 class="card-title"><?php echo $user['username']; ?></h5>
                <p class="card-text">Имейл: <?php echo $user['email']; ?></p>
            </div>
        </div>
    </div>
    <?php include 'includes/footer.php'; ?>
    <script src="assets/js/bootstrap.min.js"></script>
</body>
</html>
```

## Футер (footer.php)
```html
<footer class="bg-light text-center py-3">
    <p>&copy; 2023 Сайт за продажба на коли. Всички права запазени.</p>
</footer>
```
```
