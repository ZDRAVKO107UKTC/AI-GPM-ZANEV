<?php include '../includes/header.php'; ?>
<div class="container mt-5">
    <h1>Вход</h1>
    <form action="login_process.php" method="post">
        <div class="form-group">
            <label for="username">Потребителско име:</label>
            <input type="text" name="username" id="username" class="form-control" required>
        </div>
        <div class="form-group">
            <label for="password">Парола:</label>
            <input type="password" name="password" id="password" class="form-control" required>
        </div>
        <button type="submit" class="btn btn-primary">Вход</button>
    </form>
</div>
<?php include '../includes/footer.php'; ?>
