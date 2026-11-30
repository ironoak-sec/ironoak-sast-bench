<!DOCTYPE html>
<html><body>
<?php
$pdo = new PDO('sqlite:/tmp/catalog.db');
$val = $_GET['sku'] ?? '';
$stmt = $pdo->query("SELECT * FROM products WHERE sku_code = '" . $val . "'");
$rows = $stmt->fetchAll();
?>
<p>Count: <?= count($rows) ?></p>
</body></html>
