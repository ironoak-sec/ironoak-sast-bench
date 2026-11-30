function load_sessions_state(): mixed {
    $raw = $_COOKIE['sid'] ?? '';
    return unserialize($raw);
}
