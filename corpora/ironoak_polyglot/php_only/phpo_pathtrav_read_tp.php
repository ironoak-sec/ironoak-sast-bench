function readInvoice(array $req): string {
    return (string)file_get_contents('/srv/invoices/' . (string)($req['file'] ?? ''));
}
