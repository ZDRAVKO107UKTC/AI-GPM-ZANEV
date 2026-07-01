<?php include '../includes/header.php'; ?>
<div class="container mt-5">
    <h1>Редактирай продукт</h1>
    <?php
    $id = $_GET['id'];
    include '../db_connect.php';

    $sql = "SELECT * FROM products WHERE id = ?";
    $stmt = $conn->prepare($sql);
    $stmt->bind_param("i", $id);

    $stmt->execute();
    $result = $stmt->get_result();

    if ($result->num_rows == 1) {
        $product = $result->fetch_assoc();
    } else {
        echo "Продуктът не е намерен!";
        exit;
    }

    $conn->close();
    ?>
    <form action="edit_product_process.php" method="post" enctype="multipart/form-data">
        <input type="hidden" name="id" value="<?php echo $product['id']; ?>">
        <div class="form-group">
            <label for="name">Име:</label>
            <input type="text" name="name" id="name" class="form-control" value="<?php echo htmlspecialchars($product['name']); ?>" required>
        </div>
        <div class="form-group">
            <label for="description">Описание:</label>
            <textarea name="description" id="description" class="form-control" required><?php echo htmlspecialchars($product['description']); ?></textarea>
        </div>
        <div class="form-group">
            <label for="price">Цена:</label>
            <input type="number" step="0.01" name="price" id="price" class="form-control" value="<?php echo $product['price']; ?>" required>
        </div>
        <div class="form-group">
            <label for="image">Снимка:</label>
            <input type="file" name="image" id="image" class="form-control-file">
        </div>
        <button type="submit" class="btn btn-primary">Редактирай продукт</button>
    </form>
</div>
<?php include '../includes/footer.php'; ?>
