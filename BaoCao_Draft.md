# BÁO CÁO MÔN HỌC/ĐỒ ÁN
**ĐỀ TÀI: PHÁT TRIỂN GAME 2D "TÌM ĐƯỜNG VỀ NHÀ" VÀ ỨNG DỤNG THUẬT TOÁN TÌM ĐƯỜNG (A*, HILL CLIMBING)**

---

## LỜI MỞ ĐẦU
Trong bối cảnh ngành công nghiệp trò chơi điện tử ngày càng phát triển, Trí tuệ nhân tạo (AI) đóng vai trò cốt lõi trong việc tạo ra những trải nghiệm chân thực và thử thách cho người chơi. Việc tìm đường (Pathfinding) là một trong những bài toán kinh điển và quan trọng nhất của AI trong game. 
Dự án game 2D **"Tìm Đường Về Nhà"** được thực hiện nhằm mục đích nghiên cứu, mô phỏng và đánh giá hiệu quả của các thuật toán tìm kiếm phổ biến, cụ thể là thuật toán **A* (A-Star)** và **Hill Climbing (Leo đồi)** trong một môi trường có nhiều chướng ngại vật động và tĩnh.

---

## CHƯƠNG 1: TỔNG QUAN VỀ DỰ ÁN

### 1.1. Mục tiêu của dự án
- Xây dựng hoàn chỉnh một tựa game 2D thể loại phiêu lưu sinh tồn cơ bản với đầy đủ các tính năng: điều khiển nhân vật, chiến đấu, thu thập vật phẩm, tính toán sát thương/kinh nghiệm.
- Cài đặt và tích hợp thành công hai thuật toán AI (A* và Hill Climbing) để hỗ trợ chế độ tự động chơi (Auto-play).
- So sánh, đánh giá trực quan hiệu năng và tính chính xác giữa hai thuật toán trên cùng một bản đồ.

### 1.2. Công cụ và công nghệ sử dụng
- **Ngôn ngữ lập trình:** Python (Phiên bản 3.x).
- **Thư viện chính:** Pygame (Hỗ trợ xử lý đồ họa, âm thanh, sự kiện bàn phím/chuột và vòng lặp game).
- **Môi trường phát triển:** Visual Studio Code / PyCharm.

### 1.3. Kịch bản trò chơi (Gameplay)
- Người chơi (hoặc AI) vào vai một nhân vật bị lạc trong mê cung. Mục tiêu là sống sót trước sự truy đuổi của quái vật và tìm đường trở về "Ngôi nhà xanh" an toàn.
- Game có các vật phẩm hỗ trợ: Bình HP (hồi máu), Bình EXP (tăng kinh nghiệm, thăng cấp để tăng sát thương).
- Trò chơi kết thúc khi nhân vật hết HP (Thua cuộc) hoặc chạm vào Ngôi nhà xanh (Chiến thắng).

---

## CHƯƠNG 2: PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG

### 2.1. Kiến trúc phần mềm
Dự án được xây dựng dựa trên nguyên lý Lập trình hướng đối tượng (OOP), chia thành các module độc lập giúp dễ dàng bảo trì và mở rộng:
- **`main.py`:** Quản lý vòng lặp chính của game (Game Loop), xử lý chuyển đổi các trạng thái (Menu, Đang chơi, Tạm dừng, Kết thúc) và giao diện HUD (thanh máu, cấp độ).
- **`level.py`:** Quản lý logic bản đồ dựa trên ma trận lưới (Grid-based). Chịu trách nhiệm khởi tạo vị trí tường, vật phẩm, nhân vật và quái vật.
- **`player.py`:** Định nghĩa lớp nhân vật chính. Xử lý các logic vật lý (di chuyển mượt, va chạm với tường), quản lý trạng thái tấn công và tính toán chỉ số (HP, EXP).
- **`enemy.py`:** Định nghĩa lớp quái vật. Chứa các hàm AI để quái vật tự động nhận diện và truy đuổi người chơi trong một phạm vi nhất định.

### 2.2. Thiết kế đồ họa và giao diện
- **Bản đồ:** Thiết kế theo dạng Tile-based (Lưới các ô vuông), kích thước mỗi ô (TileSize) được định nghĩa chuẩn, giúp việc áp dụng thuật toán tìm đường trên ma trận dễ dàng hơn.
- **Giao diện người dùng (HUD):** Hiển thị trực quan thanh HP (Màu đỏ), thanh EXP (Màu vàng), Cấp độ hiện tại và Nút Tạm dừng.

---

## CHƯƠNG 3: CƠ CHẾ VÀ THUẬT TOÁN TRÍ TUỆ NHÂN TẠO (AI)

Bài toán đặt ra: Tìm đường đi từ ô bắt đầu (vị trí hiện tại của nhân vật) đến ô kết thúc (Ngôi nhà xanh), đồng thời phải tránh các vật cản (tường) và cân nhắc việc né tránh hoặc tấn công quái vật.

### 3.1. Thuật toán A* (A-Star Search)
Đây là thuật toán tìm kiếm kết hợp giữa tìm kiếm theo chiều rộng và tìm kiếm tham lam, được đánh giá là tối ưu nhất cho bài toán tìm đường trên lưới.
- **Cơ chế hoạt động:** Tại mỗi bước, thuật toán chọn ô tiếp theo dựa trên hàm đánh giá `f(n) = g(n) + h(n)`.
  - `g(n)`: Chi phí thực tế từ điểm xuất phát đến ô hiện tại.
  - `h(n)`: Chi phí ước lượng (Heuristic) từ ô hiện tại đến đích (Sử dụng khoảng cách Manhattan).
- **Ứng dụng trong game:** Ở chế độ A* Mode, nhân vật luôn tìm được con đường ngắn nhất đến đích. Nếu đường bị chặn bởi quái vật, thuật toán sẽ tự động điều chỉnh đường đi hoặc quyết định tấn công để mở đường. Thuật toán đảm bảo 100% tìm ra đường nếu có đường đi tồn tại.

### 3.2. Thuật toán Hill Climbing (Leo đồi)
Đây là một dạng thuật toán tìm kiếm cục bộ (Local Search) mang tính tham lam (Greedy).
- **Cơ chế hoạt động:** Tại vị trí hiện tại, AI sẽ xét các ô kề cạnh (Trên, Dưới, Trái, Phải). Nó sẽ di chuyển sang ô có giá trị Heuristic nhỏ nhất (tức là ô có khoảng cách đường chim bay gần với đích nhất) mà không quan tâm đến bức tranh tổng thể.
- **Ứng dụng trong game:** Thuật toán xử lý rất nhanh và tốn ít bộ nhớ. Tuy nhiên, trong môi trường mê cung nhiều góc khuất chữ U, thuật toán dễ dàng bị rơi vào trạng thái "Cực trị địa phương" (Local Optimum) – nhân vật đi vào ngõ cụt và chạy lặp lại các bước mà không thể thoát ra. Điều này minh họa rất rõ nhược điểm của Hill Climbing trong thực tế.

---

## CHƯƠNG 4: KẾT QUẢ ĐẠT ĐƯỢC VÀ ĐÁNH GIÁ

### 4.1. Kết quả đạt được
- Hệ thống game hoạt động ổn định, mượt mà trên chuẩn 60 FPS.
- Các tính năng vật lý, va chạm, sát thương được xử lý chính xác.
- Hai thuật toán AI đã được cài đặt thành công, trực quan hóa được cách máy tính "suy nghĩ" khi tìm đường.
- Cho thấy rõ sự vượt trội của A* so với Hill Climbing trong các môi trường phức tạp.

### 4.2. Hạn chế
- Số lượng cấp độ (Level) và thiết kế bản đồ hiện tại còn tĩnh, chưa có hệ thống tự sinh bản đồ (Procedural Generation).
- Chuyển động (Animation) của nhân vật chưa phong phú.

### 4.3. Hướng phát triển trong tương lai
- Áp dụng thêm thuật toán Dijkstra hoặc BFS/DFS để làm phong phú thêm phần so sánh AI.
- Phát triển hệ thống tự động sinh mê cung ngẫu nhiên (Ví dụ sử dụng thuật toán Prim hoặc Kruskal).
- Bổ sung hiệu ứng âm thanh sống động và thêm các loại quái vật có hành vi (Behavior Tree) phức tạp hơn (VD: Biết phối hợp mai phục thay vì chỉ lao thẳng vào người chơi).

---

## KẾT LUẬN
Dự án "Tìm Đường Về Nhà" đã hoàn thành tốt mục tiêu đề ra là xây dựng một hệ thống phần mềm trò chơi có tính tương tác cao kết hợp với Trí tuệ nhân tạo. Việc trực tiếp lập trình và ứng dụng các thuật toán như A* và Hill Climbing vào một sản phẩm thực tế đã giúp củng cố kiến thức về cấu trúc dữ liệu, thuật toán đồ thị và kỹ năng lập trình hướng đối tượng. Dự án không chỉ dừng lại ở mức độ giải trí mà còn là một công cụ trực quan hữu ích để nghiên cứu AI trong không gian 2D.
