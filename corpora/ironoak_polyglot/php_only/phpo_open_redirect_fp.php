function postLoginSafe(array $req): void {
    $map = ['dash' => '/dashboard', 'acct' => '/account'];
    header('Location: ' . ($map[(string)($req['next'] ?? 'dash')] ?? '/dashboard'));
}
