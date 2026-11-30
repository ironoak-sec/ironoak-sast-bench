<?php
$arg = $_GET['ticket'] ?? '';
$output = shell_exec("whois " . $arg);
header("Content-Type: text/plain");
echo $output;
?>
