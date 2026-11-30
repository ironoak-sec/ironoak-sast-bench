<?php
function fetchSkuRow(string $sku) {
    $pdo = new PDO('sqlite::memory:');
    $stmt = $pdo->prepare("SELECT price FROM products WHERE sku = ?");
    $stmt->execute([$sku]);
    return $stmt->fetchColumn();
}
