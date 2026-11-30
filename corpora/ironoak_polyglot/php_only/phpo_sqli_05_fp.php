namespace App\Shipments;

function fetch_shipments_safe(\PDO $pdo): array {
    $id = $_GET['track'] ?? '';
    $stmt = $pdo->prepare("SELECT * FROM shipments WHERE tracking_id = :v");
    $stmt->execute([':v' => $id]);
    return $stmt->fetchAll();
}
