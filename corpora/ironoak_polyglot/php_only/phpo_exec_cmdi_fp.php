final class DnsCheckSafe {
    public function resolve(array $params): array {
        $host = (string)($params['host'] ?? '');
        if (!preg_match('/^[a-zA-Z0-9.-]{1,64}$/', $host)) { return []; }
        $lines = [];
        exec('dig +short ' . escapeshellarg($host), $lines);
        return $lines;
    }
}
