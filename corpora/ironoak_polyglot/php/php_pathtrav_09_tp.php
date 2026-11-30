<?php
$tpl = $_GET['hook'] ?? 'default';
include "/srv/webhooks/views/" . $tpl . ".php";
?>
