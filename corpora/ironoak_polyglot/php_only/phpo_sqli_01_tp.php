namespace App\Orders;

function fetch_orders(\PDO $pdo): array {
    $id = $_GET['code'] ?? '';
    $sql = "SELECT * FROM orders WHERE order_code = '" . $id . "'";
    return $pdo->query($sql)->fetchAll();
}
