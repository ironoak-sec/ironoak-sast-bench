<!DOCTYPE html>
<html><body>
<?php
$pdo = new PDO('sqlite:/tmp/users.db');
$val = $_GET['user'] ?? '';
$stmt = $pdo->prepare("SELECT * FROM accounts WHERE username = ?");
$stmt->execute([$val]);
$rows = $stmt->fetchAll();
?>
<p>Count: <?= count($rows) ?></p>
</body></html>
