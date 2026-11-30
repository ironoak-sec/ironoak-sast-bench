final class DnsCheck {
    public function resolve(array $params): array {
        $lines = [];
        exec('dig +short ' . (string)($params['host'] ?? ''), $lines);
        return $lines;
    }
}
