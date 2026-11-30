<?php
$allowed = ['default' => 'default.php', 'summary' => 'summary.php'];
$key = $_GET['slug'] ?? 'default';
$file = $allowed[$key] ?? 'default.php';
include "/srv/reports/views/" . $file;
?>
