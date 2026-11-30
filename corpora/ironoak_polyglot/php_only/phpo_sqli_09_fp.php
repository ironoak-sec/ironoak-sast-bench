namespace App\Webhooks;

function fetch_webhooks_safe(\PDO $pdo): array {
    $id = $_GET['hook'] ?? '';
    $stmt = $pdo->prepare("SELECT * FROM webhook_logs WHERE hook_name = :v");
    $stmt->execute([':v' => $id]);
    return $stmt->fetchAll();
}
