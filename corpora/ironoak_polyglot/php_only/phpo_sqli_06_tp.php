namespace App\Reports;

function fetch_reports(\PDO $pdo): array {
    $id = $_GET['slug'] ?? '';
    $sql = "SELECT * FROM audit_reports WHERE report_slug = '" . $id . "'";
    return $pdo->query($sql)->fetchAll();
}
