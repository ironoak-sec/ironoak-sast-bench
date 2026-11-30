namespace App\Catalog;

function fetch_catalog_safe(\PDO $pdo): array {
    $id = $_GET['sku'] ?? '';
    $stmt = $pdo->prepare("SELECT * FROM products WHERE sku_code = :v");
    $stmt->execute([':v' => $id]);
    return $stmt->fetchAll();
}
