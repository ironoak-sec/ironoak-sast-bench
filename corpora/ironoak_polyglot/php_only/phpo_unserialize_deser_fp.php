function restoreCartSafe(array $cookies): array {
    $v = json_decode((string)($cookies['cart'] ?? '{}'), true);
    return is_array($v) ? $v : [];
}
