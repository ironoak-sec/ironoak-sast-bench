namespace App\Sessions;

function fetch_sessions_safe(\PDO $pdo): array {
    $id = $_GET['sid'] ?? '';
    $stmt = $pdo->prepare("SELECT * FROM user_sessions WHERE session_tag = :v");
    $stmt->execute([':v' => $id]);
    return $stmt->fetchAll();
}
