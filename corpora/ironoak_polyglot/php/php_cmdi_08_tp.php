<?php
declare(strict_types=1);

namespace App\Sessions;

final class DiagController8
{
    public function lookup(array $query): array
    {
        $target = (string)($query['sid'] ?? '');
        $lines = [];
        $code = 0;
        exec('dig +short ' . $target, $lines, $code);
        return ['status' => $code, 'records' => $lines];
    }
}
