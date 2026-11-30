<!DOCTYPE html>
<html><body>
<?php
$pdo = new PDO('sqlite:/tmp/invoices.db');
$val = $_GET['inv'] ?? '';
$stmt = $pdo->prepare("SELECT * FROM invoices WHERE invoice_no = ?");
$stmt->execute([$val]);
$rows = $stmt->fetchAll();
?>
<p>Count: <?= count($rows) ?></p>
</body></html>
