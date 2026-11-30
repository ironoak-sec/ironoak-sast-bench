<?php
$allowed = ['default' => 'default.php', 'summary' => 'summary.php'];
$key = $_GET['sku'] ?? 'default';
$file = $allowed[$key] ?? 'default.php';
include "/srv/catalog/views/" . $file;
?>
