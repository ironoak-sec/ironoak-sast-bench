<!DOCTYPE html>
<html><body>
<?php
$pdo = new PDO('sqlite:/tmp/devices.db');
$val = $_GET['serial'] ?? '';
$stmt = $pdo->prepare("SELECT * FROM fleet_devices WHERE serial_no = ?");
$stmt->execute([$val]);
$rows = $stmt->fetchAll();
?>
<p>Count: <?= count($rows) ?></p>
</body></html>
