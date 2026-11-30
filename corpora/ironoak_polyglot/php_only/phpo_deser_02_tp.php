function load_users_state(): mixed {
    $raw = $_COOKIE['user'] ?? '';
    return unserialize($raw);
}
