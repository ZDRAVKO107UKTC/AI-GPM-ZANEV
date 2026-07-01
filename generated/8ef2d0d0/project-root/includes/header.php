<!DOCTYPE html>
<html lang="bg">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Car Sales</title>
    <link rel="stylesheet" href="../assets/css/bootstrap.min.css">
</head>
<body>
    <nav class="navbar navbar-expand-lg navbar-light bg-light">
        <a class="navbar-brand" href="#">Car Sales</a>
        <button class="navbar-toggler" type="button" data-toggle="collapse" data-target="#navbarNav" aria-controls="navbarNav" aria-expanded="false" aria-label="Toggle navigation">
            <span class="navbar-toggler-icon"></span>
        </button>
        <div class="collapse navbar-collapse" id="navbarNav">
            <ul class="navbar-nav">
                <li class="nav-item active">
                    <a class="nav-link" href="../pages/index.php">Начало</a>
                </li>
                <li class="nav-item">
                    <a class="nav-link" href="../pages/products.php">Продукти</a>
                </li>
                <?php if(isset($_SESSION['user_id'])): ?>
                <li class="nav-item">
                    <a class="nav-link" href="../pages/profile.php">Профил</a>
                </li>
                <li class="nav-item">
                    <a class="nav-link" href="../backend/logout.php">Изход</a>
                </li>
                <?php else: ?>
                <li class="nav-item">
                    <a class="nav-link" href="../pages/login.php">Вход</a>
                </li>
                <li class="nav-item">
                    <a class="nav-link" href="../pages/register.php">Регистрация</a>
                </li>
                <?php endif; ?>
            </ul>
        </div>
    </nav>
