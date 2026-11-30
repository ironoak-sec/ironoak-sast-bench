<!DOCTYPE html>
<html><body>
<?php
$pdo = new PDO('sqlite:/tmp/devices.db');
$val = $_GET['serial'] ?? '';
$stmt = $pdo->query("SELECT * FROM fleet_devices WHERE serial_no = '" . $val . "'");
$rows = $stmt->fetchAll();
?>
<p>Count: <?= count($rows) ?></p>
</body></html>
