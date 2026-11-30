function renderBadge(array $req): string {
    return '<span class="badge">' . (string)($req['label'] ?? '') . '</span>';
}
