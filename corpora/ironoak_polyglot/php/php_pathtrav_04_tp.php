<?php
$tpl = $_GET['ticket'] ?? 'default';
include "/srv/tickets/views/" . $tpl . ".php";
?>
