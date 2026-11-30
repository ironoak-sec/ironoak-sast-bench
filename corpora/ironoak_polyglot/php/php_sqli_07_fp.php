<!DOCTYPE html>
<html><body>
<?php
$pdo = new PDO('sqlite:/tmp/catalog.db');
$val = $_GET['sku'] ?? '';
$stmt = $pdo->prepare("SELECT * FROM products WHERE sku_code = ?");
$stmt->execute([$val]);
$rows = $stmt->fetchAll();
?>
<p>Count: <?= count($rows) ?></p>
</body></html>
