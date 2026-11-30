<?php
$allowed = ['default' => 'default.php', 'summary' => 'summary.php'];
$key = $_GET['hook'] ?? 'default';
$file = $allowed[$key] ?? 'default.php';
include "/srv/webhooks/views/" . $file;
?>
