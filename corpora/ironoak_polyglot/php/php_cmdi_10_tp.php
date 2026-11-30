<?php
$arg = $_GET['serial'] ?? '';
$output = shell_exec("whois " . $arg);
header("Content-Type: text/plain");
echo $output;
?>
