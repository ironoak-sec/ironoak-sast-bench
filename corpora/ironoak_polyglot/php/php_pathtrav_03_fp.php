<?php
$allowed = ['default' => 'default.php', 'summary' => 'summary.php'];
$key = $_GET['inv'] ?? 'default';
$file = $allowed[$key] ?? 'default.php';
include "/srv/invoices/views/" . $file;
?>
