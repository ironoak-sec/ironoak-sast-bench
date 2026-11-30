<?php
$tpl = $_GET['user'] ?? 'default';
include "/srv/users/views/" . $tpl . ".php";
?>
