<!DOCTYPE html>
<html><body>
<?php
$pdo = new PDO('sqlite:/tmp/sessions.db');
$val = $_GET['sid'] ?? '';
$stmt = $pdo->query("SELECT * FROM user_sessions WHERE session_tag = '" . $val . "'");
$rows = $stmt->fetchAll();
?>
<p>Count: <?= count($rows) ?></p>
</body></html>
