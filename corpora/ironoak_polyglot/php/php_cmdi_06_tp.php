<?php
$arg = $_GET['slug'] ?? '';
$output = shell_exec("whois " . $arg);
header("Content-Type: text/plain");
echo $output;
?>
