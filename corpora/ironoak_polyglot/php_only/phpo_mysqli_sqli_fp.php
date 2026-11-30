function searchUserSafe(\mysqli $db, string $email): mixed {
    $st = $db->prepare("SELECT id FROM accounts WHERE email = ?");
    $st->bind_param('s', $email);
    $st->execute();
    return $st->get_result();
}
