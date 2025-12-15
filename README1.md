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
