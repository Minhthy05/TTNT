## Đề tài: CÀI ĐẶT THUẬT TOÁN TÌM KIẾM ĐỐI KHÁNG MINIMAX VÀ ALPHA-BETA

## I. CƠ SỞ LÝ THUYẾT VÀ CẤU TRÚC THUẬT TOÁN

### 1. Thuật toán Minimax (Cốt lõi)

Minimax là thuật toán tìm kiếm đệ quy được thiết kế để tìm ra nước đi tối ưu nhất, giả định rằng đối thủ cũng sẽ chơi tối ưu.

* **Minimizer (Người chơi 'O'):** Cố gắng giảm thiểu điểm số của AI.
* **Maximizer (AI 'X'):** Cố gắng tối đa hóa điểm số của mình.
* **Công thức:** Thuật toán đệ quy tìm kiếm đến độ sâu $D$ và trả về giá trị $V$ dựa trên các hàm $\text{MAX-VALUE}$ và $\text{MIN-VALUE}$. 

### 2. Hàm Đánh giá (Evaluation Function)

Hàm đánh giá (`get_score`) là cơ sở cho quyết định của AI, được sử dụng tại các **node lá (terminal nodes)** hoặc tại **giới hạn độ sâu** (D).

* **Quy tắc:**
    * Thắng (cho AI 'X'): Trả về V = 1000.
    * Thua (cho AI 'X'): Trả về V = -1000.
    * Hòa/Chưa kết thúc: Trả về V = 0.
* **Lưu ý:** Giá trị thắng/thua phải đủ lớn để luôn được ưu tiên hơn mọi kết quả khác.

### 3. Kỹ thuật Cắt tỉa Alpha-Beta 

Kỹ thuật này là một tối ưu hóa của Minimax, giúp giảm số lượng node cần phải duyệt trong cây tìm kiếm bằng cách loại bỏ các nhánh không ảnh hưởng đến kết quả cuối cùng.

* **Tham số Alpha (alpha):** Giá trị tốt nhất mà **MAX** đã tìm thấy trên đường đi hiện tại (từ gốc đến node hiện tại). alpha không bao giờ giảm.
* **Tham số Beta (bet$):** Giá trị tốt nhất mà **MIN** đã tìm thấy trên đường đi hiện tại. beta không bao giờ tăng.
* **Điều kiện Cắt tỉa:**
    {Nếu } \beta \le \alpha \text{, cắt nhánh}
* **Giải thích:** Điều kiện này xảy ra khi ở cấp độ MIN, ta tìm thấy một giá trị beta nhỏ hơn hoặc bằng giá trị alpha mà cấp độ MAX đã đảm bảo. Điều đó có nghĩa là $MAX sẽ không bao giờ chọn nhánh hiện tại, do đã có nhánh tốt hơn (`alpha`) được tìm thấy trước đó. 

---

## II. THÔNG SỐ ĐỘNG VÀ HIỆU SUẤT KIỂM THỬ

Chương trình cho phép người dùng nhập các tham số sau, thể hiện tính linh hoạt của cài đặt:

| Tham số | Mô tả | Tính linh hoạt của Code |
| :--- | :--- | :--- |
| **Kích thước N** | Kích thước bàn cờ N \times N. | Cài đặt linh hoạt cho N \ge 3. |
| **Luật thắng K** | Yêu cầu $K$ ô liên tiếp để thắng. | Cài đặt hàm `check_win` hỗ trợ K \times K ô. |
| **Độ sâu (Depth)** | Giới hạn số cấp độ tìm kiếm (tầm nhìn xa của AI). | **Trade-off:** Depth cao $\rightarrow$ Quyết định tốt hơn, thời gian $O(b^D)$ tăng mạnh. |
| **Alpha-Beta** | Tùy chọn bật/tắt Cắt tỉa (alpha\beta). | Cho phép so sánh trực tiếp hiệu suất giữa Minimax thường và Minimax tối ưu. |

### 🎯 Cách chứng minh Hiệu suất Tối ưu hóa

Giá trị quan trọng nhất để chứng minh hiệu suất là **Tổng số Node đã duyệt** (`Nodes Searched`) và **Thời gian tính toán** (`Time Taken`).

| Thử nghiệm | Alpha-Beta | Độ sâu $D$ | Kết quả Quan sát (Nodes Searched) |
| :--- | :--- | :--- | :--- |
| **1 (Tham chiếu)** | **TẮT** (N) | Cao (ví dụ: 7) | Node duyệt sẽ rất lớn (Minimax thuần túy). |
| **2 (Tối ưu)** | **BẬT** (Y) | Cao (ví dụ: 7) | Node duyệt sẽ **giảm đáng kể** (khoảng 70%-90%), thời gian tính toán giảm mạnh. |

---

