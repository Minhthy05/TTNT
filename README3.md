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

