<!DOCTYPE html>
<html><body>
<?php
$pdo = new PDO('sqlite:/tmp/shipments.db');
$val = $_GET['track'] ?? '';
$stmt = $pdo->prepare("SELECT * FROM shipments WHERE tracking_id = ?");
$stmt->execute([$val]);
$rows = $stmt->fetchAll();
?>
<p>Count: <?= count($rows) ?></p>
</body></html>
