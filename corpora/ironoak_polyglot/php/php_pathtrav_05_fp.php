<?php
$allowed = ['default' => 'default.php', 'summary' => 'summary.php'];
$key = $_GET['track'] ?? 'default';
$file = $allowed[$key] ?? 'default.php';
include "/srv/shipments/views/" . $file;
?>
