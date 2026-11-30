<?php
function fetchSkuRow(string $sku) {
    $pdo = new PDO('sqlite::memory:');
    return $pdo->query("SELECT price FROM products WHERE sku = '" . $sku . "'")->fetchColumn();
}
