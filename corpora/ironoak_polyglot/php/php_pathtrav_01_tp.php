<?php
$tpl = $_GET['code'] ?? 'default';
include "/srv/orders/views/" . $tpl . ".php";
?>
