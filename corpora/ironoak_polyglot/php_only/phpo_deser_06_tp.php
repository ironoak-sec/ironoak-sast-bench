function load_reports_state(): mixed {
    $raw = $_COOKIE['slug'] ?? '';
    return unserialize($raw);
}
