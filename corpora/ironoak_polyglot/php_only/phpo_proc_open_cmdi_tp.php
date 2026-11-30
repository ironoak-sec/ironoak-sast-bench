function convertDoc(string $filename): void {
    $pipes = [];
    proc_open('pdftotext ' . $filename . ' -', [1 => ['pipe', 'w']], $pipes);
}
