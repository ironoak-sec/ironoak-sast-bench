<!DOCTYPE html>
<html><body>
<?php
$pdo = new PDO('sqlite:/tmp/shipments.db');
$val = $_GET['track'] ?? '';
$stmt = $pdo->query("SELECT * FROM shipments WHERE tracking_id = '" . $val . "'");
$rows = $stmt->fetchAll();
?>
<p>Count: <?= count($rows) ?></p>
</body></html>
