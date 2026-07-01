<?php include '../includes/header.php'; ?>
<div class="container mt-5">
    <h1>Регистрация</h1>
    <form action="register_process.php" method="post" enctype="multipart/form-data">
        <div class="form-group">
            <label for="username">Потребителско име:</label>
            <input type="text" name="username" id="username" class="form-control" required>
        </div>
        <div class="form-group">
            <label for="email">Имейл:</label>
            <input type="email" name="email" id="email" class="form-control" required>
        </div>
        <div class="form-group">
            <label for="password">Парола:</label>
            <input type="password" name="password" id="password" class="form-control" required>
        </div>
        <div class="form-group">
            <label for="profile_image">Снимка:</label>
            <input type="file" name="profile_image" id="profile_image" class="form-control-file">
        </div>
        <button type="submit" class="btn btn-primary">Регистрирай се</button>
    </form>
</div>
<?php include '../includes/footer.php'; ?>
