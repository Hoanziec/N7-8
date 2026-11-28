<?php
if (session_status() === PHP_SESSION_NONE) session_start();
$DB_HOST='127.0.0.1'; $DB_NAME='greensort'; $DB_USER='root'; $DB_PASS='';
try {
  $pdo = new PDO("mysql:host=$DB_HOST;dbname=$DB_NAME;charset=utf8mb4",$DB_USER,$DB_PASS,[
    PDO::ATTR_ERRMODE=>PDO::ERRMODE_EXCEPTION,
    PDO::ATTR_DEFAULT_FETCH_MODE=>PDO::FETCH_ASSOC
  ]);
} catch(PDOException $e) {
  http_response_code(500);
  die('Không kết nối được MySQL. Hãy kiểm tra XAMPP và cấu hình config/db.php. Chi tiết: '.htmlspecialchars($e->getMessage()));
}
?>