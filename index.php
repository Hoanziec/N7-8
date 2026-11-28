<?php require_once __DIR__.'/config/db.php'; ?>
<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>GreenSort AI</title><link rel="stylesheet" href="style.css"></head><body>
<?php include 'partials/nav.php'; ?>
<main><section class="hero"><div><p class="eyebrow">REALWASTE • AI CLASSIFICATION</p><h1>GreenSort</h1><h2>Nhận diện và phân loại rác thông minh</h2><p>Chụp hoặc tải ảnh rác lên để AI phân tích, tìm hiểu cách phân loại và gửi báo cáo tình trạng rác tại khu vực của bạn.</p><a class="btn" href="recognize.php">Bắt đầu nhận diện</a></div><div class="hero-box"><div><b>9</b><span>Nhóm rác AI</span></div><div><b>AI</b><span>Deep learning</span></div><div><b>24/7</b><span>Gửi báo cáo</span></div></div></section>
<section class="container"><div class="title"><h2>Các chức năng chính</h2><p>GreenSort hỗ trợ nhận diện, hướng dẫn, phản ánh và theo dõi dữ liệu.</p></div><div class="cards">
<a class="card" href="guide.php"><h3>01. Hướng dẫn phân loại</h3><p>Chọn một trong 9 nhóm rác để xem đặc điểm, ví dụ và cách xử lý.</p></a>
<a class="card" href="recognize.php"><h3>02. Nhận diện bằng AI</h3><p>Phân tích ảnh bằng mô hình học sâu đã huấn luyện trên RealWaste.</p></a>
<a class="card" href="report.php"><h3>03. Báo cáo tình trạng rác</h3><p>Gửi phản ánh và theo dõi trạng thái xử lý.</p></a>
<a class="card" href="stats.php"><h3>04. Thống kê</h3><p>Theo dõi số lượng báo cáo và tình hình xử lý qua biểu đồ.</p></a></div></section></main>
<?php include 'partials/footer.php'; ?></body></html>