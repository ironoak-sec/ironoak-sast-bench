function fetchWebhook(array $req): string {
    $ch = curl_init((string)($req['url'] ?? ''));
    curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
    return (string)curl_exec($ch);
}
