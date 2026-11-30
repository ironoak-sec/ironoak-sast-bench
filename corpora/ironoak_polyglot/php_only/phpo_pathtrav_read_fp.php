function readInvoiceSafe(array $req): string {
    $base = realpath('/srv/invoices');
    $full = realpath($base . '/' . basename((string)($req['file'] ?? '')));
    if ($full === false || !str_starts_with($full, $base . '/')) { return ''; }
    return (string)file_get_contents($full);
}
