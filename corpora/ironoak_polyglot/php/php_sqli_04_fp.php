<!DOCTYPE html>
<html><body>
<?php
$pdo = new PDO('sqlite:/tmp/tickets.db');
$val = $_GET['ticket'] ?? '';
$stmt = $pdo->prepare("SELECT * FROM support_tickets WHERE ticket_key = ?");
$stmt->execute([$val]);
$rows = $stmt->fetchAll();
?>
<p>Count: <?= count($rows) ?></p>
</body></html>
