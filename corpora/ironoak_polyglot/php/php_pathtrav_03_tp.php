<?php
$tpl = $_GET['inv'] ?? 'default';
include "/srv/invoices/views/" . $tpl . ".php";
?>
