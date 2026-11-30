function callUpstream(): string {
    $ch = curl_init('https://billing.internal/v1');
    curl_setopt($ch, CURLOPT_SSL_VERIFYPEER, false);
    curl_setopt($ch, CURLOPT_SSL_VERIFYHOST, 0);
    return (string)curl_exec($ch);
}
