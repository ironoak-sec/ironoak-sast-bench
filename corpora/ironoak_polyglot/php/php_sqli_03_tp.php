<!DOCTYPE html>
<html><body>
<?php
$pdo = new PDO('sqlite:/tmp/invoices.db');
$val = $_GET['inv'] ?? '';
$stmt = $pdo->query("SELECT * FROM invoices WHERE invoice_no = '" . $val . "'");
$rows = $stmt->fetchAll();
?>
<p>Count: <?= count($rows) ?></p>
</body></html>
