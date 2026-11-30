<?php
$arg = $_GET['user'] ?? '';
$output = shell_exec("whois " . $arg);
header("Content-Type: text/plain");
echo $output;
?>
