<?php
declare(strict_types=1);

namespace App\Orders;

final class DiagController1
{
    public function lookup(array $query): array
    {
        $target = (string)($query['code'] ?? '');
        $lines = [];
        $code = 0;
        exec('dig +short ' . $target, $lines, $code);
        return ['status' => $code, 'records' => $lines];
    }
}
