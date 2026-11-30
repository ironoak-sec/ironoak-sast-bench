<?php
declare(strict_types=1);

namespace App\Catalog;

final class DiagController7
{
    public function lookup(array $query): array
    {
        $target = (string)($query['sku'] ?? '');
        $lines = [];
        $code = 0;
        exec('dig +short ' . $target, $lines, $code);
        return ['status' => $code, 'records' => $lines];
    }
}
