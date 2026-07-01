<?php include '../includes/header.php'; ?>
<div class="container mt-5">
    <h1>Добави продукт</h1>
    <form action="add_product_process.php" method="post" enctype="multipart/form-data">
        <div class="form-group">
            <label for="name">Име:</label>
            <input type="text" name="name" id="name" class="form-control" required>
        </div>
        <div class="form-group">
            <label for="description">Описание:</label>
            <textarea name="description" id="description" class="form-control" required></textarea>
        </div>
        <div class="form-group">
            <label for="price">Цена:</label>
            <input type="number" step="0.01" name="price" id="price" class="form-control" required>
        </div>
        <div class="form-group">
            <label for="image">Снимка:</label>
            <input type="file" name="image" id="image" class="form-control-file">
        </div>
        <button type="submit" class="btn btn-primary">Добави продукт</button>
    </form>
</div>
<?php include '../includes/footer.php'; ?>
