<!DOCTYPE html>
<html><body>
<?php
$pdo = new PDO('sqlite:/tmp/orders.db');
$val = $_GET['code'] ?? '';
$stmt = $pdo->query("SELECT * FROM orders WHERE order_code = '" . $val . "'");
$rows = $stmt->fetchAll();
?>
<p>Count: <?= count($rows) ?></p>
</body></html>
