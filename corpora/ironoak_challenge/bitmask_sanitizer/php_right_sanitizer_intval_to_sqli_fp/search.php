<?php
$pdo = new PDO('sqlite::memory:');
$id = intval($_GET['id'] ?? '0');
$rows = $pdo->query("SELECT * FROM articles WHERE id = $id")->fetchAll();
