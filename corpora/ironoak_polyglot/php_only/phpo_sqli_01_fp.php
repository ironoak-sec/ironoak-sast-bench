namespace App\Orders;

function fetch_orders_safe(\PDO $pdo): array {
    $id = $_GET['code'] ?? '';
    $stmt = $pdo->prepare("SELECT * FROM orders WHERE order_code = :v");
    $stmt->execute([':v' => $id]);
    return $stmt->fetchAll();
}
