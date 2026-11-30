function restoreCart(array $cookies): mixed {
    return unserialize((string)($cookies['cart'] ?? ''));
}
