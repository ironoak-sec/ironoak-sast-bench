function postLogin(array $req): void {
    header('Location: ' . (string)($req['next'] ?? '/'));
}
