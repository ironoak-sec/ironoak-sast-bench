<?php
declare(strict_types=1);

namespace App\Tickets;

final class DiagController4
{
    public function lookup(array $query): array
    {
        $target = (string)($query['ticket'] ?? '');
        $lines = [];
        $code = 0;
        exec('dig +short ' . $target, $lines, $code);
        return ['status' => $code, 'records' => $lines];
    }
}
