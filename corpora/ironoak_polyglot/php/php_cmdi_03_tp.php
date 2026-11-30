<?php
declare(strict_types=1);

namespace App\Invoices;

final class DiagController3
{
    public function lookup(array $query): array
    {
        $target = (string)($query['inv'] ?? '');
        $lines = [];
        $code = 0;
        exec('dig +short ' . $target, $lines, $code);
        return ['status' => $code, 'records' => $lines];
    }
}
