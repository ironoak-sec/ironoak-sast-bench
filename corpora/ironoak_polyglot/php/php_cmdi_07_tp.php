<?php
$arg = $_GET['sku'] ?? '';
$output = shell_exec("whois " . $arg);
header("Content-Type: text/plain");
echo $output;
?>
