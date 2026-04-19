# 🎮 HƯỚNG DẪN CÀI ĐẶT VÀ SỬ DỤNG: TÌM ĐƯỜNG VỀ NHÀ (2D GAME)

**Tài liệu này cung cấp hướng dẫn toàn diện về cách thiết lập môi trường, cài đặt, vận hành và hiểu rõ cấu trúc dự án game "Tìm Đường Về Nhà" (Find the Way Home).**

---

## 📑 MỤC LỤC
1. [Giới thiệu chung](#1-giới-thiệu-chung)
2. [Yêu cầu hệ thống](#2-yêu-cầu-hệ-thống)
3. [Hướng dẫn cài đặt](#3-hướng-dẫn-cài-đặt)
4. [Hướng dẫn sử dụng & Khởi chạy](#4-hướng-dẫn-sử-dụng--khởi-chạy)
5. [Cơ chế Gameplay & Điều khiển](#5-cơ-chế-gameplay--điều-khiển)
6. [Hệ thống Trí tuệ Nhân tạo (AI)](#6-hệ-thống-trí-tuệ-nhân-tạo-ai)
7. [Cấu trúc mã nguồn (Dành cho Developer)](#7-cấu-trúc-mã-nguồn-dành-cho-developer)
8. [Xử lý sự cố thường gặp (FAQ)](#8-xử-lý-sự-cố-thường-gặp-faq)

---

## 1. GIỚI THIỆU CHUNG
**"Tìm Đường Về Nhà"** là một tựa game 2D thuộc thể loại phiêu lưu sinh tồn. Người chơi (hoặc AI) sẽ điều khiển nhân vật vượt qua một mê cung chứa nhiều chướng ngại vật và quái vật để tìm đường trở về "Ngôi nhà xanh" an toàn.
- **Ngôn ngữ phát triển:** Python 3.x
- **Framework/Thư viện đồ họa:** Pygame
- **Điểm nhấn kỹ thuật:** Tích hợp thuật toán tìm đường thông minh (A* Search) và thuật toán Leo đồi (Hill Climbing) cho hệ thống Auto-play.

---

## 2. YÊU CẦU HỆ THỐNG
Để trải nghiệm game mượt mà và không gặp lỗi, hệ thống của bạn cần đáp ứng các tiêu chí sau:

### Cấu hình phần cứng (Khuyến nghị):
- **CPU:** Tối thiểu Dual-core 2.0 GHz
- **RAM:** Từ 4GB trở lên
- **VGA:** Có hỗ trợ tăng tốc đồ họa cơ bản (Integrated Graphics là đủ)
- **Đĩa cứng:** Trống ít nhất 100MB cho mã nguồn và tài nguyên ảnh/âm thanh

### Môi trường phần mềm:
- **Hệ điều hành:** Windows 10/11, macOS, hoặc Linux.
- **Trình thông dịch:** Python 3.7 hoặc mới hơn (Khuyến nghị bản 3.10+).
- **Thư viện phụ thuộc chính:** Pygame 2.5.2 (Chi tiết trong `requirements.txt`).

---

## 3. HƯỚNG DẪN CÀI ĐẶT
Vui lòng tuân thủ các bước dưới đây để thiết lập môi trường phát triển/chơi game chuẩn xác nhất.

### Bước 1: Chuẩn bị mã nguồn
Mở Terminal hoặc Command Prompt, di chuyển đến thư mục chứa mã nguồn game:
```bash
cd d:\Mygame2D\TIMDUONGVENHA - Copy
```

### Bước 2: Thiết lập Môi trường ảo (Virtual Environment)
Sử dụng môi trường ảo giúp cách ly các thư viện của game với hệ thống, tránh xung đột.
- **Tạo môi trường ảo mới (Nếu chưa có):**
  ```bash
  python -m venv .venv
  ```
- **Kích hoạt môi trường ảo:**
  - *Trên Windows (Command Prompt / PowerShell):*
    ```bash
    .venv\Scripts\activate
    ```
  - *Trên macOS / Linux:*
    ```bash
    source .venv/bin/activate
    ```
*(Dấu hiệu thành công: Bạn sẽ thấy chữ `(.venv)` xuất hiện ở đầu dòng lệnh).*

### Bước 3: Cài đặt các gói phụ thuộc (Dependencies)
Thực thi lệnh sau để cài đặt toàn bộ thư viện cần thiết:
```bash
pip install -r requirements.txt
```
*(Nếu cài đặt thành công, Pygame và các thư viện liên quan sẽ sẵn sàng hoạt động).*

---

## 4. HƯỚNG DẪN SỬ DỤNG & KHỞI CHẠY
Sau khi hoàn tất cài đặt, hãy đảm bảo bạn vẫn đang ở trong môi trường ảo `(.venv)`.
Khởi chạy game bằng lệnh:
```bash
python main.py
```
**Giao diện Menu chính (Main Menu):**
Khi game khởi động, một giao diện điều hướng sẽ xuất hiện cho phép bạn lựa chọn:
- Bắt đầu chơi tự do (Player Mode).
- Xem AI tự động chơi (A* Mode hoặc Hill Climbing Mode).
- Thoát game.

---

## 5. CƠ CHẾ GAMEPLAY & ĐIỀU KHIỂN

### 🎯 Mục tiêu tối thượng
Sống sót qua các đợt tấn công của quái vật, thu thập vật phẩm và chạm vào **Ngôi Nhà Xanh** (Điểm đích) để hoàn thành vòng chơi.

### ⌨️ Cấu hình phím bấm (Player Mode)
- **Hệ thống di chuyển:** Sử dụng `W`, `A`, `S`, `D` hoặc `⬅️ ⬆️ ⬇️ ➡️` để đi lên/xuống/trái/phải.
- **Hệ thống chiến đấu:** Nhấn `Space` (Phím cách) hoặc `J` để tấn công quái vật bằng vũ khí cận chiến.
- **Hệ thống Menu/Pause:** Nhấn `Esc` để tạm dừng trò chơi và mở bảng điều khiển phụ.

### 🎒 Tương tác vật thể (Entities)
| Biểu tượng / Vật thể | Chức năng & Tương tác |
| :--- | :--- |
| **Nhân vật chính** | Chịu sự điều khiển của người chơi. Có các chỉ số sinh tồn: **HP** (Máu) và **EXP** (Kinh nghiệm). |
| **Quái vật (Enemy)** | Đuổi theo người chơi trong một bán kính nhất định. Gây sát thương (-20 HP) nếu chạm vào. Có thể bị tiêu diệt bằng đòn tấn công. |
| **Bình Kinh Nghiệm** | Màu vàng. Tăng điểm EXP khi nhặt. Đủ EXP sẽ Level Up (Tăng sát thương cơ bản). |
| **Bình Hồi Phục (HP)** | Màu đỏ. Hồi 40 HP khi nhặt, tối đa không vượt quá lượng HP gốc. |
| **Tường/Chướng ngại** | Vật cản tĩnh. Giới hạn phạm vi di chuyển của mọi thực thể. |
| **Ngôi Nhà Xanh** | Vùng chiến thắng (Win Zone). |

---

## 6. HỆ THỐNG TRÍ TUỆ NHÂN TẠO (AI)
Trò chơi tích hợp hai thuật toán AI cốt lõi dành cho tính năng Auto-play, mang tính giáo dục và trình diễn:

1. **Chế độ A* (A-Star Search):** 
   - **Đặc điểm:** Thuật toán tối ưu, luôn tìm được đường đi ngắn nhất (Shortest Path) từ vị trí hiện tại đến Đích.
   - **Cơ chế:** Kết hợp hàm Heuristic (tính toán khoảng cách Manhattan/Euclid) và chi phí thực tế. AI tự động né tường, tìm đường vòng và phản công khi có quái vật chặn đường.
2. **Chế độ Hill Climbing (Leo đồi):**
   - **Đặc điểm:** Thuật toán tham lam (Greedy).
   - **Cơ chế:** Tại mỗi bước, AI sẽ tính toán và ưu tiên di chuyển vào ô có khoảng cách đường chim bay gần đích nhất. Tuy nhiên, AI có rủi ro bị mắc kẹt tại *điểm cực trị địa phương* (Local Optimum) như góc chết chữ U.

---

## 7. CẤU TRÚC MÃ NGUỒN (Dành cho Developer)
Dự án được thiết kế theo mô hình Hướng đối tượng (OOP), phân chia module rõ ràng:

```text
TIMDUONGVENHA/
├── main.py           # Core Game Loop, quản lý State, màn hình HUD, tích hợp thuật toán AI.
├── settings.py       # Configuration: Hằng số FPS, TILESIZE, kích thước cửa sổ (1200x800), mã màu.
├── level.py          # Level Manager: Load Map, xây dựng ma trận lưới (Grid), quản lý vật thể.
├── player.py         # Player Entity: Xử lý logic vật lý, va chạm, tính toán HP/EXP/ATK.
├── enemy.py          # Enemy AI & Entity: Thuật toán dò đường cho quái, xử lý sát thương nhận/gây ra.
├── requirements.txt  # Danh sách dependencies.
└── assets/           # Thư mục chứa tài nguyên đa phương tiện
    ├── sprites/      # Hình ảnh nhân vật, tileset, UI.
    └── sounds/       # Hiệu ứng âm thanh (BGM, SFX).
```

---

## 8. XỬ LÝ SỰ CỐ THƯỜNG GẶP (FAQ)

- **Lỗi `ModuleNotFoundError: No module named 'pygame'`:**
  *Nguyên nhân:* Bạn chưa cài đặt thư viện hoặc cài nhầm môi trường.
  *Khắc phục:* Đảm bảo đã activate `.venv` và chạy lệnh `pip install -r requirements.txt`.
- **Game chạy bị giật/lag (Low FPS):**
  *Nguyên nhân:* Quá nhiều tiến trình chạy ngầm hoặc phần cứng không đáp ứng.
  *Khắc phục:* Đóng các ứng dụng không cần thiết. Kiểm tra lại thiết lập `FPS` trong file `settings.py`.
- **Lỗi không tìm thấy file ảnh/âm thanh:**
  *Khắc phục:* Đảm bảo bạn chạy lệnh `python main.py` đúng tại thư mục gốc của project (chứa file main.py), thay vì chạy từ một thư mục con.

---
*Tài liệu được cập nhật dựa trên phiên bản mới nhất của dự án. Chúc bạn có những phút giây giải trí và học tập hiệu quả!*
