<?php
$tpl = $_GET['sid'] ?? 'default';
include "/srv/sessions/views/" . $tpl . ".php";
?>
