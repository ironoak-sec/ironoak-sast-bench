<?php
$allowed = ['default' => 'default.php', 'summary' => 'summary.php'];
$key = $_GET['ticket'] ?? 'default';
$file = $allowed[$key] ?? 'default.php';
include "/srv/tickets/views/" . $file;
?>
