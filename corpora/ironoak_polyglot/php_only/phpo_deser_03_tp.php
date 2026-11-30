function load_invoices_state(): mixed {
    $raw = $_COOKIE['inv'] ?? '';
    return unserialize($raw);
}
