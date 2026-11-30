function load_invoices_state_safe(): array {
    $raw = $_COOKIE['inv'] ?? '{}';
    $decoded = json_decode($raw, true);
    return is_array($decoded) ? $decoded : [];
}
