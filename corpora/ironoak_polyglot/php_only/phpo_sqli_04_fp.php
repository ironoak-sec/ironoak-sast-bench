namespace App\Tickets;

function fetch_tickets_safe(\PDO $pdo): array {
    $id = $_GET['ticket'] ?? '';
    $stmt = $pdo->prepare("SELECT * FROM support_tickets WHERE ticket_key = :v");
    $stmt->execute([':v' => $id]);
    return $stmt->fetchAll();
}
