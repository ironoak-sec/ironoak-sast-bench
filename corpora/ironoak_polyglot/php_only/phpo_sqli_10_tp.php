namespace App\Devices;

function fetch_devices(\PDO $pdo): array {
    $id = $_GET['serial'] ?? '';
    $sql = "SELECT * FROM fleet_devices WHERE serial_no = '" . $id . "'";
    return $pdo->query($sql)->fetchAll();
}
