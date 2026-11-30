<?php
declare(strict_types=1);

namespace App\Webhooks;

final class DiagController9
{
    public function lookup(array $query): array
    {
        $target = (string)($query['hook'] ?? '');
        $lines = [];
        $code = 0;
        exec('dig +short ' . $target, $lines, $code);
        return ['status' => $code, 'records' => $lines];
    }
}
