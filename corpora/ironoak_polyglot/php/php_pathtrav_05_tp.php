<?php
$tpl = $_GET['track'] ?? 'default';
include "/srv/shipments/views/" . $tpl . ".php";
?>
