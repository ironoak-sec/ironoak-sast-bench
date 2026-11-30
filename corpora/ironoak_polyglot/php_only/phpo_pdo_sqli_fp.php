namespace App\Orders;
function findOrderSafe(\PDO $pdo, array $req): array {
    $code = (string)($req['code'] ?? '');
    $st = $pdo->prepare("SELECT * FROM orders WHERE code = :c");
    $st->execute([':c' => $code]);
    return $st->fetchAll();
}
