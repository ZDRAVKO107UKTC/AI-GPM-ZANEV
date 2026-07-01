<?php include '../includes/header.php'; ?>
<div class="container mt-5">
    <h1>Изтрий продукт</h1>
    <?php
    $id = $_GET['id'];
    include '../db_connect.php';

    $sql = "DELETE FROM products WHERE id = ?";
    $stmt = $conn->prepare($sql);
    $stmt->bind_param("i", $id);

    if ($stmt->execute()) {
        $_SESSION['message'] = "Продуктът е успешно изтрит!";
        header('Location: ../pages/products.php');
    } else {
        echo "Грешка при изтриването на продукта: " . $stmt->error;
    }

    $stmt->close();
    conn->close();
    ?>
</div>
<?php include '../includes/footer.php'; ?>
