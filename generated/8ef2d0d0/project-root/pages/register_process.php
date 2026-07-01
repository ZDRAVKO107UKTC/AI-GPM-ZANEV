<?php
session_start();
include '../db_connect.php';
include '../functions.php';

$username = sanitize_input($_POST['username']);
$email = sanitize_input($_POST['email']);
$password = $_POST['password'];
$profile_image = $_FILES['profile_image'];

if ($profile_image['error'] == UPLOAD_ERR_OK) {
    $target_dir = "../assets/images/";
    $target_file = $target_dir . basename($profile_image["name"]);
    move_uploaded_file($profile_image["tmp_name"], $target_file);
} else {
    $target_file = null;
}

$password_hash = hash_password($password);

$sql = "INSERT INTO users (username, email, password_hash, profile_image) VALUES (?, ?, ?, ?)";
$stmt = $conn->prepare($sql);
$stmt->bind_param("ssss", $username, $email, $password_hash, $target_file);

if ($stmt->execute()) {
    $_SESSION['message'] = "Регистрацията е успешна!";
    header('Location: ../pages/login.php');
} else {
    echo "Грешка при регистрацията: " . $stmt->error;
}

$stmt->close();
$conn->close();
?>
