namespace App\Sessions;

function fetch_sessions(\PDO $pdo): array {
    $id = $_GET['sid'] ?? '';
    $sql = "SELECT * FROM user_sessions WHERE session_tag = '" . $id . "'";
    return $pdo->query($sql)->fetchAll();
}
