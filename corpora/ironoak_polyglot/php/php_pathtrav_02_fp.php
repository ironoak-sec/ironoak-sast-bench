<?php
$allowed = ['default' => 'default.php', 'summary' => 'summary.php'];
$key = $_GET['user'] ?? 'default';
$file = $allowed[$key] ?? 'default.php';
include "/srv/users/views/" . $file;
?>
