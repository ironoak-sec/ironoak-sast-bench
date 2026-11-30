<?php
declare(strict_types=1);

namespace App\Shipments;

final class DiagController5
{
    public function lookup(array $query): array
    {
        $target = (string)($query['track'] ?? '');
        $lines = [];
        $code = 0;
        exec('dig +short ' . $target, $lines, $code);
        return ['status' => $code, 'records' => $lines];
    }
}
