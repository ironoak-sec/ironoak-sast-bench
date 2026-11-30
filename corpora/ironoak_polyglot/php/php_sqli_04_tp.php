<!DOCTYPE html>
<html><body>
<?php
$pdo = new PDO('sqlite:/tmp/tickets.db');
$val = $_GET['ticket'] ?? '';
$stmt = $pdo->query("SELECT * FROM support_tickets WHERE ticket_key = '" . $val . "'");
$rows = $stmt->fetchAll();
?>
<p>Count: <?= count($rows) ?></p>
</body></html>
