namespace App\Shipments;

function fetch_shipments(\PDO $pdo): array {
    $id = $_GET['track'] ?? '';
    $sql = "SELECT * FROM shipments WHERE tracking_id = '" . $id . "'";
    return $pdo->query($sql)->fetchAll();
}
