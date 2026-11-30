function load_webhooks_state(): mixed {
    $raw = $_COOKIE['hook'] ?? '';
    return unserialize($raw);
}
