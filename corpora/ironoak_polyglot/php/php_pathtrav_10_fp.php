<?php
$allowed = ['default' => 'default.php', 'summary' => 'summary.php'];
$key = $_GET['serial'] ?? 'default';
$file = $allowed[$key] ?? 'default.php';
include "/srv/devices/views/" . $file;
?>
