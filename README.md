# 🌟 BÀI THỰC HÀNH 1: THUẬT TOÁN TÌM KIẾM A* VÀ AKT
MSSV: 2045230105 | Họ và Tên: Lê Ngọc Minh Thy

---

## 1. 💡 Tóm tắt Đề tài

Cài đặt và so sánh hiệu năng giữa thuật toán tìm kiếm tối ưu A* và thuật toán tham lam AKT (Best-First Search) trên bài toán tìm đường trên lưới (Grid Search).

## 2. 📖 Cơ sở Lý thuyết

### A. Thuật toán A* (A-Star)

A* là thuật toán tìm kiếm thông minh tối ưu, sử dụng hàm đánh giá f(n) để xác định node tiếp theo:
f(n) = g(n) + h(n)
* **g(n):** Chi phí thực tế từ Start đến $n$.
* **h(n):** Chi phí ước tính (Heuristic) từ $n$ đến Goal.

### B. Thuật toán AKT (Best-First Search)

AKT là một thuật toán tham lam (Greedy), chỉ tập trung vào việc ước tính khoảng cách đến đích, bỏ qua chi phí thực tế:
f(n) = h(n)

## 3. ⚙️ Hướng dẫn Chạy Demo (Thông số động)

Chương trình cho phép người dùng tương tác với các thông số sau:

| Thông số | Giá trị người dùng nhập | Mục đích |
| :--- | :--- | :--- |
| **Thuật toán** | `1` (A*) hoặc `2` (AKT) | So sánh Tối ưu và Tham lam. |
| **Heuristic** | `1` (Manhattan) hoặc `2` (Euclidean) | So sánh ảnh hưởng của hàm ước tính. |
| **Kích thước Lưới** | $R, C$ (số hàng, số cột) | Kiểm tra khả năng mở rộng. |

## 4. 📈 Kết quả Demo và So sánh

### Kịch bản thử nghiệm:

* **Input:** Bản đồ 5x5, Start (2, 3), Goal (1, 2), Heuristic: Manhattan.

| Thuật toán | Chi phí $G$ | Node đã duyệt | Nhận xét |
| :--- | :--- | :--- | :--- |
| **A\*** | 2.00 | 3 | Đảm bảo **Tối ưu** chi phí. |
| **AKT** | 2.00 | 2 | **Nhanh hơn** (ít Node duyệt hơn) do tính tham lam, nhưng không đảm bảo tối ưu trong mọi trường hợp (chỉ vì g=0 trong f). |

## 5. 📂 Cấu trúc Code

Chương trình được xây dựng theo mô hình OOP:

* **`Class Node`**: Quản lý trạng thái, chi phí ($f, g, h$) và Node cha.
* **`Class AStarSolver`**: Chứa logic tìm kiếm chính, quản lý `Open List` (dùng `heapq`) và `Closed Set`.
* **Hàm Heuristic**: Các hàm độc lập `manhattan_distance` và `euclidean_distance`.

---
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

## Đề tài: CÀI ĐẶT THUẬT TOÁN PHÂN CỤM K-MEANS VÀ PHÂN LOẠI K-NN


---

## I. GIỚI THIỆU VÀ PHÂN BIỆT THUẬT TOÁN

Dự án này cài đặt hai thuật toán nền tảng của Machine Learning, sử dụng **Khoảng cách Euclidean** làm cơ sở đo lường sự tương đồng giữa các điểm dữ liệu.

| Tiêu chí | K-MEANS (Phân cụm) | K-NN (Phân loại) |
| :--- | :--- | :--- |
| **Loại hình Học** | Học không giám sát (Unsupervised Learning) | Học có giám sát (Supervised Learning) |
| **Mục đích** | **Phân cụm** (Tìm cấu trúc ẩn) trong dữ liệu chưa có nhãn. | **Phân loại/Dự đoán nhãn** cho điểm dữ liệu mới. |
| **Vai trò của K** | Số lượng cụm (nhóm) cần chia. | Số lượng láng giềng gần nhất để bỏ phiếu. |
| **Ứng dụng** | Phân khúc khách hàng, Phát hiện gian lận/bất thường. | Chẩn đoán bệnh lý, Nhận dạng mẫu, Hệ thống gợi ý. |

### Cơ chế Lõi: Khoảng cách Euclidean

mathbf{p}, mathbf{q} = sqrt{sum_{i=1}^{n} (p_i - q_i)^2}
Hàm này được sử dụng trong cả hai thuật toán để đo độ gần gũi/khác biệt giữa các điểm dữ liệu.

---

## II. CƠ CHẾ HOẠT ĐỘNG CHI TIẾT

### 1. K-MEANS (Phân cụm)

Thuật toán hoạt động theo chu trình lặp: 

* **Bước 1: Khởi tạo:** Chọn $K$ tâm cụm ngẫu nhiên.
* **Bước 2: Gán (Assignment):** Gán mỗi điểm dữ liệu vào cụm có tâm gần nhất (dùng khoảng cách Euclidean).
* **Bước 3: Cập nhật (Update):** Tính lại vị trí tâm cụm mới bằng cách lấy **trung bình cộng** (trọng tâm) của tất cả các điểm thuộc cụm đó.
* **Bước 4: Hội tụ:** Lặp lại cho đến khi vị trí của các tâm cụm không thay đổi đáng kể nữa.

### 2. K-NN (Phân loại)

Thuật toán hoạt động theo quy trình 3 bước khi có một điểm dữ liệu mới ($P_{new}$): 

* **Bước 1: Tính khoảng cách:** Tính khoảng cách Euclidean từ $P_{new}$ đến **tất cả** các điểm trong tập dữ liệu huấn luyện (đã có nhãn).
* **Bước 2: Chọn láng giềng:** Sắp xếp khoảng cách và chọn $K$ điểm dữ liệu gần nhất ($K$-Nearest Neighbors).
* **Bước 3: Bỏ phiếu đa số (Majority Vote):** Nhãn được gán cho $P_{new}$ là nhãn phổ biến nhất trong $K$ láng giềng được chọn.

---

## III. THAM SỐ ĐỘNG VÀ HIỆU SUẤT KIỂM THỬ

| Tham số | Mô tả | Ứng dụng trong Demo |
| :--- | :--- | :--- |
| **Thuật toán** | Chọn K-Means (1) hoặc K-NN (2). | Kiểm tra tính mô-đun của code. |
| **Giá trị K** | Số cụm (K-Means) hoặc Số láng giềng (K-NN). | **K-Means:** Thay đổi K để xem dữ liệu được chia nhóm khác nhau như thế nào. **K-NN:** Thay đổi K để xem kết quả bỏ phiếu đa số có thay đổi không (ví dụ: K=1 vs K=5). |
| **Điểm mới ($P_{new}$)**| Tọa độ điểm cần phân loại (chỉ K-NN). | Kiểm tra khả năng dự đoán của mô hình với các điểm nằm gần ranh giới phân loại. |

---


