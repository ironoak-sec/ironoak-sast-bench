<?php
declare(strict_types=1);

namespace App\Reports;

final class DiagController6
{
    public function lookup(array $query): array
    {
        $target = (string)($query['slug'] ?? '');
        $lines = [];
        $code = 0;
        exec('dig +short ' . $target, $lines, $code);
        return ['status' => $code, 'records' => $lines];
    }
}
