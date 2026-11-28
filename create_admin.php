<?php
require_once __DIR__.'/../config/db.php';
if(PHP_SAPI!=='cli'){http_response_code(403);exit("Chỉ chạy bằng command line.\n");}
if($argc<3){exit("Cách dùng: php tools/create_admin.php <username> <password>\n");}
$username=$argv[1];$password=$argv[2];if(strlen($password)<10)exit("Mật khẩu cần ít nhất 10 ký tự.\n");
$hash=password_hash($password,PASSWORD_DEFAULT);
$q=$pdo->prepare("INSERT INTO admins(username,password_hash) VALUES(?,?) ON DUPLICATE KEY UPDATE password_hash=VALUES(password_hash)");
$q->execute([$username,$hash]);echo "Đã tạo/cập nhật tài khoản quản trị: $username\n";
