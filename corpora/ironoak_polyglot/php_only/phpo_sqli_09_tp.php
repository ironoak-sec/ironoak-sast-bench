namespace App\Webhooks;

function fetch_webhooks(\PDO $pdo): array {
    $id = $_GET['hook'] ?? '';
    $sql = "SELECT * FROM webhook_logs WHERE hook_name = '" . $id . "'";
    return $pdo->query($sql)->fetchAll();
}
