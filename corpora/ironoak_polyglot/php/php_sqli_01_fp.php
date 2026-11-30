<!DOCTYPE html>
<html><body>
<?php
$pdo = new PDO('sqlite:/tmp/orders.db');
$val = $_GET['code'] ?? '';
$stmt = $pdo->prepare("SELECT * FROM orders WHERE order_code = ?");
$stmt->execute([$val]);
$rows = $stmt->fetchAll();
?>
<p>Count: <?= count($rows) ?></p>
</body></html>
