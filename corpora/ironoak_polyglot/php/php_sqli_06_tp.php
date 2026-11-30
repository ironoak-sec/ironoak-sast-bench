<!DOCTYPE html>
<html><body>
<?php
$pdo = new PDO('sqlite:/tmp/reports.db');
$val = $_GET['slug'] ?? '';
$stmt = $pdo->query("SELECT * FROM audit_reports WHERE report_slug = '" . $val . "'");
$rows = $stmt->fetchAll();
?>
<p>Count: <?= count($rows) ?></p>
</body></html>
