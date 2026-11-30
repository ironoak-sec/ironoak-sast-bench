<?php
$arg = $_GET['serial'] ?? '';
if (!preg_match('/^[a-zA-Z0-9.-]+$/', $arg)) {
    http_response_code(400);
    exit;
}
$output = shell_exec("whois " . escapeshellarg($arg));
header("Content-Type: text/plain");
echo htmlspecialchars((string)$output, ENT_QUOTES, 'UTF-8');
?>
