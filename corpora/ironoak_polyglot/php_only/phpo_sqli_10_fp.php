namespace App\Devices;

function fetch_devices_safe(\PDO $pdo): array {
    $id = $_GET['serial'] ?? '';
    $stmt = $pdo->prepare("SELECT * FROM fleet_devices WHERE serial_no = :v");
    $stmt->execute([':v' => $id]);
    return $stmt->fetchAll();
}
