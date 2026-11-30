function renderBadgeSafe(array $req): string {
    $clean = htmlspecialchars((string)($req['label'] ?? ''), ENT_QUOTES, 'UTF-8');
    return '<span class="badge">' . $clean . '</span>';
}
