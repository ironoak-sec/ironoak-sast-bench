function callUpstreamSafe(): string {
    $ch = curl_init('https://billing.internal/v1');
    curl_setopt($ch, CURLOPT_SSL_VERIFYPEER, true);
    curl_setopt($ch, CURLOPT_SSL_VERIFYHOST, 2);
    return (string)curl_exec($ch);
}
