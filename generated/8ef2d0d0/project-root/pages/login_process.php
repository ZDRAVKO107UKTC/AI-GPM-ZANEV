<?php
session_start();
include '../db_connect.php';
include '../functions.php';

$username = sanitize_input($_POST['username']);
$password = $_POST['password'];

$sql = "SELECT * FROM users WHERE username = ?";
$stmt = $conn->prepare($sql);
$stmt->bind_param("s", $username);

$stmt->execute();
$result = $stmt->get_result();

if ($result->num_rows == 1) {
    $user = $result->fetch_assoc();
    if (verify_password($password, $user['password_hash'])) {
        $_SESSION['user_id'] = $user['id'];
        $_SESSION['username'] = $user['username'];
        header('Location: ../pages/products.php');
    } else {
        echo "Грешка при влизане!";
    }
} else {
    echo "Грешка при влизане!";
}

$stmt->close();
$conn->close();
?>
