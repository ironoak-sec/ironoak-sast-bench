function convertDocSafe(string $filename): void {
    $pipes = [];
    proc_open(['/usr/bin/pdftotext', basename($filename), '-'], [1 => ['pipe', 'w']], $pipes);
}
