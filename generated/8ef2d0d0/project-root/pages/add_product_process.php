<?php
session_start();
include '../db_connect.php';

$name = $_POST['name'];
$description = $_POST['description'];
$price = $_POST['price'];
$image = $_FILES['image'];

if ($image['error'] == UPLOAD_ERR_OK) {
    $target_dir = "../assets/images/";
    $target_file = $target_dir . basename($image["name"]);
    move_uploaded_file($image["tmp_name"], $target_file);
} else {
    $target_file = null;
}

$sql = "INSERT INTO products (name, description, price, image) VALUES (?, ?, ?, ?)";
$stmt = $conn->prepare($sql);
$stmt->bind_param("sssd", $name, $description, $price, $target_file);

if ($stmt->execute()) {
    $_SESSION['message'] = "Продуктът е успешно добавен!";
    header('Location: ../pages/products.php');
} else {
    echo "Грешка при добавянето на продукта: " . $stmt->error;
}

$stmt->close();
$conn->close();
?>
