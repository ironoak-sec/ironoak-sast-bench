<?php
$tpl = $_GET['sku'] ?? 'default';
include "/srv/catalog/views/" . $tpl . ".php";
?>
