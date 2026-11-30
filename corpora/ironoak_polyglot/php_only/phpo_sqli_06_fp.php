namespace App\Reports;

function fetch_reports_safe(\PDO $pdo): array {
    $id = $_GET['slug'] ?? '';
    $stmt = $pdo->prepare("SELECT * FROM audit_reports WHERE report_slug = :v");
    $stmt->execute([':v' => $id]);
    return $stmt->fetchAll();
}
