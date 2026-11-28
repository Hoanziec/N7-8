
# GreenSort AI – bản nâng cấp

## Có gì trong bản này?
- Nhận diện ảnh bằng mô hình học sâu MobileNetV2 (TensorFlow), không còn chọn ngẫu nhiên.
- Huấn luyện 9 lớp theo RealWaste: Cardboard, Food Organics, Glass, Metal, Miscellaneous Trash, Paper, Plastic, Textile Trash, Vegetation.
- Hỗ trợ ảnh mới ngoài tập huấn luyện; trả về xác suất từng lớp. Nếu độ tin cậy thấp, hệ thống cảnh báo cần kiểm tra thay vì khẳng định sai.
- Hướng dẫn: bấm từng loại rác, thông tin hiện ngay bên dưới thẻ đã chọn.
- Báo cáo lưu trong MySQL; người dùng xem trạng thái Chưa xử lý/Đã xử lý và phản hồi quản trị.
- Trang quản trị riêng để đăng nhập, xem báo cáo, cập nhật trạng thái và phản hồi.
- Thống kê có KPI, biểu đồ cột, tròn, đường và bảng theo loại rác.

## Quan trọng về AI
ZIP ban đầu KHÔNG chứa ảnh dataset RealWaste hoặc model đã huấn luyện. Vì vậy không thể có model nhận diện thật được huấn luyện sẵn trong gói này. Bản này cung cấp pipeline huấn luyện và tích hợp hoàn chỉnh; cần tải dataset RealWaste, đặt đúng thư mục rồi chạy `ai/train.py`. Không dùng dự đoán ngẫu nhiên hoặc giả độ tin cậy.

Mô hình phân loại 9 lớp chỉ phân biệt trong 9 nhóm đã huấn luyện. Ảnh ngoài dataset vẫn có thể được dự đoán theo lớp gần nhất. Hệ thống dùng ngưỡng tin cậy để báo "không chắc chắn", nhưng không thể đảm bảo nhận biết mọi vật thể ngoài 9 nhóm.

## 1. Cài môi trường
- Cài XAMPP (Apache + MySQL + PHP 8+).
- Cài Python 3.10 hoặc 3.11.
- Giải nén thư mục `GreenSort_AI` vào `C:\xampp\htdocs\GreenSort_AI` (Windows) hoặc thư mục htdocs tương ứng.
- Mở XAMPP, bật Apache và MySQL.
- Vào phpMyAdmin, import file `database/schema.sql`.

## 2. Cấu hình database
Mở `config/db.php`, chỉnh DB_HOST, DB_NAME, DB_USER, DB_PASS nếu máy bạn khác mặc định.
Mặc định: host `127.0.0.1`, database `greensort`, user `root`, password rỗng.

## 3. Tạo tài khoản quản trị
Mở terminal tại thư mục dự án và chạy:
`php tools/create_admin.php admin your-strong-password`
Sau đó đăng nhập tại `http://localhost/GreenSort_AI/admin/login.php`.
Đổi `your-strong-password` thành mật khẩu riêng của bạn. Không dùng mật khẩu ví dụ.

## 4. Huấn luyện AI
Tải RealWaste dataset từ nguồn bạn đang sử dụng. Sắp xếp ảnh thành thư mục theo cấu trúc:
```
ai/data/RealWaste/
  Cardboard/
  Food Organics/
  Glass/
  Metal/
  Miscellaneous Trash/
  Paper/
  Plastic/
  Textile Trash/
  Vegetation/
```
Tên thư mục phải đúng 9 tên lớp trên. Cài thư viện:
`cd ai`
`python -m venv .venv`
Windows: `.venv\Scripts\activate`
macOS/Linux: `source .venv/bin/activate`
`pip install -r requirements.txt`
`python train.py`
Sau khi huấn luyện thành công, model được lưu tại `ai/models/greensort.keras` và nhãn tại `ai/models/class_names.json`.

## 5. Chạy AI API
Trong môi trường Python đã kích hoạt:
`uvicorn api:app --host 127.0.0.1 --port 8000`
Kiểm tra `http://127.0.0.1:8000/health`.
Giữ cửa sổ terminal này chạy khi sử dụng nhận diện AI.

## 6. Mở website
Truy cập `http://localhost/GreenSort_AI/`.
Không mở file HTML trực tiếp hoặc dùng Live Server vì báo cáo/quản trị cần PHP + MySQL.

## 7. Phạm vi và giới hạn
- Báo cáo và trạng thái được chia sẻ qua MySQL trên cùng máy chủ.
- Đây là bản chạy localhost; muốn nhiều người dùng từ internet cần triển khai hosting/server và bảo mật bổ sung.
- AI chỉ có thể nhận diện đáng tin cậy sau khi bạn huấn luyện bằng dataset, kiểm tra độ chính xác và điều chỉnh ngưỡng.
