<?php
require_once 'query.php';
function getProductPrice(string $sku) {
    return fetchSkuRow(trim($sku));
}
