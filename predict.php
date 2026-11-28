<?php
header('Content-Type: application/json; charset=utf-8');
if($_SERVER['REQUEST_METHOD']!=='POST'||empty($_FILES['image'])){http_response_code(400);echo json_encode(['error'=>'Thiếu ảnh gửi lên.']);exit;}
$f=$_FILES['image'];if($f['error']!==UPLOAD_ERR_OK){http_response_code(400);echo json_encode(['error'=>'Tải ảnh lên thất bại.']);exit;}
if($f['size']>8*1024*1024){http_response_code(413);echo json_encode(['error'=>'Ảnh tối đa 8 MB.']);exit;}
$mime=(new finfo(FILEINFO_MIME_TYPE))->file($f['tmp_name']);if(!in_array($mime,['image/jpeg','image/png','image/webp'])){http_response_code(415);echo json_encode(['error'=>'Chỉ hỗ trợ JPG, PNG hoặc WEBP.']);exit;}
$ch=curl_init('http://127.0.0.1:8000/predict');$cfile=new CURLFile($f['tmp_name'],$mime,$f['name']);
curl_setopt_array($ch,[CURLOPT_POST=>true,CURLOPT_POSTFIELDS=>['file'=>$cfile],CURLOPT_RETURNTRANSFER=>true,CURLOPT_TIMEOUT=>60]);
$out=curl_exec($ch);$err=curl_error($ch);$code=curl_getinfo($ch,CURLINFO_HTTP_CODE);curl_close($ch);
if($out===false){http_response_code(503);echo json_encode(['error'=>'Không kết nối được AI API. Hãy chạy dịch vụ Python ở cổng 8000. '.$err]);exit;}
http_response_code($code);echo $out;
?>