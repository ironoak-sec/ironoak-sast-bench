<?php
declare(strict_types=1);

namespace App\Devices;

final class DiagController10
{
    public function lookup(array $query): array
    {
        $target = (string)($query['serial'] ?? '');
        $lines = [];
        $code = 0;
        exec('dig +short ' . $target, $lines, $code);
        return ['status' => $code, 'records' => $lines];
    }
}
