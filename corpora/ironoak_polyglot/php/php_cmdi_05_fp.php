<?php
declare(strict_types=1);

namespace App\Shipments;

final class DiagControllerSafe5
{
    public function lookup(array $query): array
    {
        $target = (string)($query['track'] ?? '');
        if (!preg_match('/^[a-zA-Z0-9.-]{1,64}$/', $target)) {
            return ['status' => 400, 'records' => []];
        }
        $lines = [];
        $code = 0;
        exec('dig +short ' . escapeshellarg($target), $lines, $code);
        return ['status' => $code, 'records' => $lines];
    }
}
