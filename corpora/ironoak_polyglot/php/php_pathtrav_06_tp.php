<?php
$tpl = $_GET['slug'] ?? 'default';
include "/srv/reports/views/" . $tpl . ".php";
?>
