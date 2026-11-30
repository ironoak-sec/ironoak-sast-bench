<?php
$allowed = ['default' => 'default.php', 'summary' => 'summary.php'];
$key = $_GET['sid'] ?? 'default';
$file = $allowed[$key] ?? 'default.php';
include "/srv/sessions/views/" . $file;
?>
