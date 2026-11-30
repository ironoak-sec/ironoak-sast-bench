<!DOCTYPE html>
<html><body>
<?php
$pdo = new PDO('sqlite:/tmp/users.db');
$val = $_GET['user'] ?? '';
$stmt = $pdo->query("SELECT * FROM accounts WHERE username = '" . $val . "'");
$rows = $stmt->fetchAll();
?>
<p>Count: <?= count($rows) ?></p>
</body></html>
