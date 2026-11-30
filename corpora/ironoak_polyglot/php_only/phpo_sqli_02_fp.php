namespace App\Users;

function fetch_users_safe(\PDO $pdo): array {
    $id = $_GET['user'] ?? '';
    $stmt = $pdo->prepare("SELECT * FROM accounts WHERE username = :v");
    $stmt->execute([':v' => $id]);
    return $stmt->fetchAll();
}
