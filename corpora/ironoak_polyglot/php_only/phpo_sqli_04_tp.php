namespace App\Tickets;

function fetch_tickets(\PDO $pdo): array {
    $id = $_GET['ticket'] ?? '';
    $sql = "SELECT * FROM support_tickets WHERE ticket_key = '" . $id . "'";
    return $pdo->query($sql)->fetchAll();
}
