function searchUser(\mysqli $db, string $email): mixed {
    return $db->query("SELECT id FROM accounts WHERE email = '$email'");
}
