<?php
$allowed = ['default' => 'default.php', 'summary' => 'summary.php'];
$key = $_GET['code'] ?? 'default';
$file = $allowed[$key] ?? 'default.php';
include "/srv/orders/views/" . $file;
?>
