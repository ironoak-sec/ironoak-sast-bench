namespace App\Orders;
function findOrder(\PDO $pdo, array $req): array {
    $code = (string)($req['code'] ?? '');
    return $pdo->query("SELECT * FROM orders WHERE code = '" . $code . "'")->fetchAll();
}
