<?php include '../includes/header.php'; ?>
<div class="container mt-5">
    <h1>Продукти</h1>
    <?php if(isset($_SESSION['user_id'])): ?>
        <a href="../pages/add_product.php" class="btn btn-primary mb-3">Добави продукт</a>
    <?php endif; ?>
    <table class="table">
        <thead>
            <tr>
                <th>Име</th>
                <th>Описание</th>
                <th>Цена</th>
                <?php if(isset($_SESSION['user_id'])): ?>
                    <th>Действия</th>
                <?php endif; ?>
            </tr>
        </thead>
        <tbody>
            <?php
            include '../db_connect.php';

            $sql = "SELECT * FROM products";
            $result = $conn->query($sql);

            if ($result->num_rows > 0) {
                while ($row = $result->fetch_assoc()) {
                    echo "<tr>";
                    echo "<td>" . htmlspecialchars($row['name']) . "</td>";
                    echo "<td>" . htmlspecialchars($row['description']) . "</td>";
                    echo "<td>" . htmlspecialchars($row['price']) . " лв.</td>";
                    if(isset($_SESSION['user_id'])): 
                        echo "<td><a href='edit_product.php?id=" . $row['id'] . "' class='btn btn-warning'>Редактирай</a> <a href='delete_product.php?id=" . $row['id'] . "' class='btn btn-danger'>Изтрий</a></td>";
                    endif;
                    echo "</tr>";
                }
            } else {
                echo "<tr><td colspan='4'>Няма налични продукти.</td></tr>";
            }

            $conn->close();
            ?>
        </tbody>
    </table>
</div>
<?php include '../includes/footer.php'; ?>
