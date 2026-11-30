<!DOCTYPE html>
<html><body>
<?php
$pdo = new PDO('sqlite:/tmp/webhooks.db');
$val = $_GET['hook'] ?? '';
$stmt = $pdo->query("SELECT * FROM webhook_logs WHERE hook_name = '" . $val . "'");
$rows = $stmt->fetchAll();
?>
<p>Count: <?= count($rows) ?></p>
</body></html>
