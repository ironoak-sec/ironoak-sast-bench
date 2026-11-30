<?php
$pdo = new PDO('sqlite::memory:');
$q = htmlspecialchars($_GET['q'] ?? '', ENT_NOQUOTES);
$rows = $pdo->query("SELECT * FROM articles WHERE title = '$q'")->fetchAll();
