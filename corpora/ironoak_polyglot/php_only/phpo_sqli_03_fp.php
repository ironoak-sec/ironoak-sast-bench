namespace App\Invoices;

function fetch_invoices_safe(\PDO $pdo): array {
    $id = $_GET['inv'] ?? '';
    $stmt = $pdo->prepare("SELECT * FROM invoices WHERE invoice_no = :v");
    $stmt->execute([':v' => $id]);
    return $stmt->fetchAll();
}
