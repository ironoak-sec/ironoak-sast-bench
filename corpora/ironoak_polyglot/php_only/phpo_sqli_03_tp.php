namespace App\Invoices;

function fetch_invoices(\PDO $pdo): array {
    $id = $_GET['inv'] ?? '';
    $sql = "SELECT * FROM invoices WHERE invoice_no = '" . $id . "'";
    return $pdo->query($sql)->fetchAll();
}
