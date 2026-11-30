namespace App\Catalog;

function fetch_catalog(\PDO $pdo): array {
    $id = $_GET['sku'] ?? '';
    $sql = "SELECT * FROM products WHERE sku_code = '" . $id . "'";
    return $pdo->query($sql)->fetchAll();
}
