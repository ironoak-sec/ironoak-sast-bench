<?php
$tpl = $_GET['serial'] ?? 'default';
include "/srv/devices/views/" . $tpl . ".php";
?>
