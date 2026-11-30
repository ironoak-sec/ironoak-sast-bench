namespace App\Users;

function fetch_users(\PDO $pdo): array {
    $id = $_GET['user'] ?? '';
    $sql = "SELECT * FROM accounts WHERE username = '" . $id . "'";
    return $pdo->query($sql)->fetchAll();
}
