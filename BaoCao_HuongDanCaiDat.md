# CHƯƠNG ...: HƯỚNG DẪN CÀI ĐẶT VÀ SỬ DỤNG CHƯƠNG TRÌNH

*(Phần này được thiết kế theo chuẩn văn bản Báo cáo, bạn có thể copy toàn bộ và đưa vào file Word làm một Chương riêng hoặc Phụ lục)*

---

## 1. Yêu cầu môi trường và hệ thống

Để đảm bảo chương trình (game) hoạt động ổn định, mượt mà và không xảy ra xung đột, máy tính cần đáp ứng các tiêu chuẩn cơ bản sau:

### 1.1. Yêu cầu phần cứng
- **Bộ vi xử lý (CPU):** Intel Core i3 / AMD Ryzen 3 hoặc tương đương trở lên (Tối thiểu Dual-core 2.0 GHz).
- **Bộ nhớ trong (RAM):** 4GB trở lên.
- **Card đồ họa (VGA):** Đồ họa tích hợp (Integrated Graphics) là đủ đáp ứng.
- **Dung lượng lưu trữ:** Trống tối thiểu 100MB cho mã nguồn và các tệp tài nguyên (hình ảnh, âm thanh).

### 1.2. Yêu cầu phần mềm
- **Hệ điều hành:** Hỗ trợ đa nền tảng (Windows 10/11, macOS, Linux).
- **Ngôn ngữ nền tảng:** Python phiên bản 3.7 trở lên (Khuyến nghị sử dụng Python 3.10+).
- **Thư viện bên thứ ba:** Pygame phiên bản 2.5.2 (Thư viện chuyên dụng hỗ trợ lập trình game 2D trên Python).

---

## 2. Hướng dẫn cài đặt chi tiết

Dưới đây là các bước thao tác tuần tự để thiết lập môi trường và cài đặt các thành phần cần thiết cho dự án.

### 2.1. Chuẩn bị mã nguồn và Môi trường dòng lệnh
1. Tải toàn bộ mã nguồn của dự án (Source code) và giải nén vào một thư mục lưu trữ (Ví dụ: `D:\Mygame2D\TIMDUONGVENHA`).
2. Mở cửa sổ dòng lệnh (Terminal đối với macOS/Linux, hoặc Command Prompt / PowerShell đối với Windows) và trỏ đường dẫn đến thư mục chứa mã nguồn:
   ```bash
   cd D:\Mygame2D\TIMDUONGVENHA - Copy
   ```

### 2.2. Khởi tạo và kích hoạt môi trường ảo (Virtual Environment)
Việc sử dụng môi trường ảo giúp cách ly các thư viện của dự án với các thư viện chung của hệ điều hành, đảm bảo không gây lỗi xung đột phiên bản.
1. **Khởi tạo môi trường ảo:**
   ```bash
   python -m venv .venv
   ```
2. **Kích hoạt môi trường ảo:**
   - Đối với hệ điều hành Windows:
     ```bash
     .venv\Scripts\activate
     ```
   - Đối với hệ điều hành macOS / Linux:
     ```bash
     source .venv/bin/activate
     ```
   *(Lưu ý: Sau khi kích hoạt thành công, dòng lệnh sẽ xuất hiện tiền tố `(.venv)` ở phía trước).*

### 2.3. Cài đặt các thư viện phụ thuộc (Dependencies)
Tất cả các thư viện cần thiết đã được khai báo sẵn trong tập tin `requirements.txt`. Thực thi câu lệnh sau để tự động tải và cài đặt:
```bash
pip install -r requirements.txt
```
Hệ thống sẽ tiến hành tải gói `pygame==2.5.2` (và các gói liên quan nếu có) từ kho lưu trữ PyPI.

---

## 3. Hướng dẫn sử dụng chương trình

### 3.1. Khởi chạy trò chơi
Sau khi hoàn tất cài đặt, từ cửa sổ dòng lệnh (vẫn đang trong môi trường ảo), thực thi tập tin chính của hệ thống để khởi động trò chơi:
```bash
python main.py
```

### 3.2. Giao diện Menu chính (Main Menu)
Sau khi khởi chạy, hệ thống sẽ hiển thị Giao diện Menu chính. Tại đây, người dùng có thể lựa chọn các chế độ:
- **Chế độ người chơi (Player Mode):** Tự điều khiển nhân vật bằng thao tác tay.
- **Chế độ AI - A*:** Chạy mô phỏng tính năng Auto-play bằng thuật toán A-Star.
- **Chế độ AI - Hill Climbing:**    .

*(Người viết báo cáo có thể chèn [Hình ảnh chụp màn hình Giao diện Menu chính] vào đây)*

### 3.3. Thao tác điều khiển (Dành cho Chế độ Người chơi)
Hệ thống hỗ trợ các tổ hợp phím cơ bản để tương tác:
- **Hệ thống di chuyển:** Sử dụng cụm phím `W`, `A`, `S`, `D` hoặc `Các phím mũi tên` để điều hướng nhân vật theo 4 hướng (Lên, Xuống, Trái, Phải).
- **Hệ thống chiến đấu:** Nhấn phím `Space` (Phím cách) hoặc phím `J` để kích hoạt đòn tấn công cận chiến tiêu diệt quái vật.
- **Tạm dừng / Menu phụ:** Nhấn phím `Esc` để dừng mọi tiến trình của game và mở bảng Pause Menu.

### 3.4. Giao diện Gameplay và Các thông số (HUD)
Trong quá trình chơi, góc trên màn hình (Heads-Up Display - HUD) sẽ hiển thị các chỉ số sinh tồn của nhân vật:
1. **Thanh Máu (HP - Health Points):** Hiển thị lượng máu hiện tại. Nếu chạm trán quái vật, HP sẽ bị trừ. Người chơi có thể nhặt "Bình màu đỏ" để hồi phục.
2. **Thanh Kinh nghiệm (EXP) và Cấp độ (Level):** Tăng lên khi tiêu diệt quái vật hoặc nhặt "Bình màu vàng". Khi đầy thanh EXP, nhân vật sẽ thăng cấp (Level Up) và được gia tăng sát thương tấn công.
3. **Mục tiêu:** Di chuyển nhân vật vượt qua các chướng ngại vật, né hoặc tiêu diệt quái vật để đi đến "Ngôi Nhà Xanh" - Điểm kết thúc màn chơi (Win Zone).

*(Người viết báo cáo có thể chèn [Hình ảnh chụp màn hình lúc nhân vật đang di chuyển / chiến đấu] vào đây)*

### 3.5. Chạy mô phỏng các thuật toán Trí tuệ nhân tạo (AI)
Nếu chọn chế độ AI tại Menu:
- **Chế độ A*:** Màn hình sẽ tự động hiển thị lộ trình (có thể có hiệu ứng vẽ đường) nhân vật tính toán từ vị trí đứng đến Ngôi nhà xanh. Nhân vật sẽ tự động di chuyển tối ưu nhất, tự đánh quái nếu cản đường.
- **Chế độ Hill Climbing:** Tương tự, nhưng nhân vật sẽ chỉ nhìn vào khoảng cách đường chim bay để di chuyển, người dùng có thể quan sát được hiện tượng nhân vật đi vào "ngõ cụt" và loay hoay không thoát ra được (Local Optimum).

---

## 4. Xử lý các lỗi (Troubleshooting) thường gặp

1. **Lỗi báo `ModuleNotFoundError: No module named 'pygame'`**
   - **Nguyên nhân:** Môi trường chưa được cài đặt thư viện hoặc chưa kích hoạt môi trường ảo.
   - **Cách xử lý:** Kiểm tra lại bước kích hoạt `.venv` và chạy lại lệnh `pip install -r requirements.txt`.

2. **Lỗi không tìm thấy hình ảnh hoặc âm thanh (File Not Found)**
   - **Nguyên nhân:** Chạy file `main.py` từ một thư mục gốc sai.
   - **Cách xử lý:** Đảm bảo cửa sổ dòng lệnh đang trỏ đúng vào thư mục chứa file `main.py` (`D:\Mygame2D\TIMDUONGVENHA - Copy`) trước khi chạy lệnh khởi động.
