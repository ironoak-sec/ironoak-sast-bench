<?php
require_once 'service.php';
$sku = $_GET['sku'] ?? '';
echo getProductPrice($sku);
