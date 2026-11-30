function fetchWebhookSafe(array $req): string {
    $allowed = ['a' => 'https://hooks.internal/a', 'b' => 'https://hooks.internal/b'];
    $url = $allowed[(string)($req['id'] ?? 'a')] ?? $allowed['a'];
    $ch = curl_init($url);
    curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
    return (string)curl_exec($ch);
}
