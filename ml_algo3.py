import math
import random
from collections import Counter
import time

# === 1. TẬP DỮ LIỆU MẪU (Dữ liệu Trọng lượng vs Đường kính) ===
# Data format: (Trọng lượng_g, Đường kính_cm)
SAMPLE_DATA_KMEANS_FRUIT = [
    # Nhóm 1: Nhỏ & Nhẹ (Giả định Nho/Cherry)
    (10, 2.0), (12, 2.2), (15, 2.5), (20, 3.0),
    # Nhóm 2: Trung bình (Giả định Mận/Chanh)
    (50, 4.5), (55, 4.8), (60, 5.0), (70, 5.5),
    # Nhóm 3: Lớn & Nặng (Giả định Táo/Cam)
    (150, 7.0), (160, 7.5), (170, 8.0), (180, 8.2)
]

# Data format: (Trọng lượng_g, Đường kính_cm, Nhãn_Trái_cây)
# Label: 'Táo' hoặc 'Cam'
SAMPLE_DATA_KNN_FRUIT = [
    # Táo (Thường hơi nặng và đường kính trung bình)
    (160, 7.5, 'Táo'), (155, 7.2, 'Táo'), (170, 7.8, 'Táo'), (180, 8.0, 'Táo'),
    # Cam (Thường hơi nhẹ hơn Táo, đường kính lớn hơn Táo cùng trọng lượng)
    (140, 7.8, 'Cam'), (150, 8.0, 'Cam'), (165, 8.5, 'Cam'), (175, 8.8, 'Cam')
]


# === 2. HÀM CƠ SỞ: KHOẢNG CÁCH EUCLIDEAN ===
def euclidean_distance(point1, point2):
    """Tính khoảng cách Euclidean giữa hai điểm (Đo lường sự khác biệt về trọng lượng/đường kính)."""
    # point1 = (w1, d1), point2 = (w2, d2)
    sum_sq = 0
    for i in range(len(point1)):
        # Tính (w1-w2)^2 + (d1-d2)^2
        sum_sq += (point1[i] - point2[i]) ** 2
    return math.sqrt(sum_sq)


# ====================================================================
# === 3. THUẬT TOÁN K-MEANS (Phân cụm: Tìm nhóm trái cây tự nhiên) ===
# ====================================================================

def initialize_centroids(data, K):
    """Chọn K điểm ngẫu nhiên làm tâm cụm ban đầu (K tâm cụm trái cây)."""
    return random.sample(data, K)

def assign_clusters(data, centroids):
    """Gán mỗi trái cây vào cụm có tâm gần nhất."""
    assignments = [[] for _ in range(len(centroids))]
    for fruit in data:
        # Khoảng cách nhỏ nhất -> Cụm gần nhất
        distances = [euclidean_distance(fruit, centroid) for centroid in centroids]
        closest_centroid_index = distances.index(min(distances))
        assignments[closest_centroid_index].append(fruit)
    return assignments

def update_centroids(assignments):
    """Cập nhật tâm cụm mới (Trọng tâm/Trung bình cộng của các trái cây trong cụm)."""
    new_centroids = []
    for cluster in assignments:
        if not cluster:
            new_centroids.append(None) 
            continue
            
        num_dims = len(cluster[0])
        new_centroid = []
        for d in range(num_dims):
            # Tính trung bình cho từng chiều (Trọng lượng trung bình, Đường kính trung bình)
            avg_dim = sum(point[d] for point in cluster) / len(cluster)
            new_centroid.append(avg_dim)
        new_centroids.append(tuple(new_centroid))
    return [c for c in new_centroids if c is not None]


def kmeans_clustering(data, K, max_iters=100):
    """Hàm chính của K-Means: Lặp lại Gán và Cập nhật cho đến khi hội tụ."""
    start_time = time.time()
    
    centroids = initialize_centroids(data, K)
    
    for iteration in range(max_iters):
        assignments = assign_clusters(data, centroids)
        new_centroids = update_centroids(assignments)
        
        # Kiểm tra Hội tụ (Tâm cụm không thay đổi)
        if all(c in centroids for c in new_centroids):
            print(f"-> Hội tụ tại lần lặp thứ {iteration + 1}.")
            break
        
        centroids = new_centroids
    
    time_taken = time.time() - start_time
    
    print(f"\n[K-MEANS] Phân cụm trái cây thành {K} nhóm.")
    print(f"Thời gian tính toán: {time_taken:.4f} giây | Số lần lặp: {iteration + 1}")
    print("---------------------------------------")
    
    # Hiển thị kết quả:
    for i, cluster in enumerate(assignments):
        # Trọng tâm cụm: (Trọng lượng_tb, Đường kính_tb)
        print(f"Cụm {i + 1} (Trọng tâm {centroids[i]}): {len(cluster)} điểm")
        print(f"  Ví dụ điểm: {cluster[:3]}...") # Chỉ in 3 điểm đầu
            
    return assignments


# ====================================================================
# === 4. THUẬT TOÁN K-NN (Phân loại: Dự đoán loại trái cây) ===
# ====================================================================

def knn_classify(train_data, new_fruit, K):
    """
    Hàm chính của K-NN.
    Dự đoán loại trái cây mới dựa trên K trái cây lân cận gần nhất.
    """
    start_time = time.time()
    
    distances = []
    
    # 1. Tính khoảng cách từ trái cây mới đến TẤT CẢ trái cây mẫu
    for item in train_data:
        # Lấy tọa độ (Trọng lượng, Đường kính)
        data_point = item[:-1] 
        label = item[-1] # Nhãn ('Táo'/'Cam')
        
        # Dùng hàm Euclidean
        dist = euclidean_distance(data_point, new_fruit)
        distances.append((dist, label))
        
    # 2. Sắp xếp và chọn ra K láng giềng gần nhất
    distances.sort(key=lambda x: x[0]) 
    k_nearest_neighbors = distances[:K]
    
    # 3. Bỏ phiếu đa số (Majority Vote)
    neighbor_labels = [label for dist, label in k_nearest_neighbors]
    
    # Đếm số lượng 'Táo' và 'Cam' trong K láng giềng
    most_common_label = Counter(neighbor_labels).most_common(1)[0][0]
    
    time_taken = time.time() - start_time
    
    print(f"\n[K-NN] Phân loại trái cây mới {new_fruit} (W, D) với K = {K}")
    print(f"Thời gian tính toán: {time_taken:.6f} giây")
    print("---------------------------------------")
    print(f"K={K} láng giềng gần nhất: {k_nearest_neighbors}")
    print(f"Kết quả bỏ phiếu: {neighbor_labels}")
    print(f"-> DỰ ĐOÁN: Trái cây mới là một loại {most_common_label}")
    
    return most_common_label


# ====================================================================
# === 5. CHẠY DEMO TƯƠNG TÁC (TÍCH HỢP) ===
# ====================================================================

def main_demo():
    print("==============================================")
    print("  DEMO PHÂN CỤM & PHÂN LOẠI TRÁI CÂY (K-MEANS & K-NN)")
    print("==============================================")
    
    # Chọn thuật toán
    while True:
        try:
            choice = int(input("Chọn thuật toán (1: K-Means, 2: K-NN): "))
            if choice in [1, 2]:
                break
            else:
                print("Vui lòng nhập 1 hoặc 2.")
        except ValueError:
            print("Vui lòng nhập số nguyên.")
            
    # Lấy tham số động K
    while True:
        try:
            K = int(input(f"Nhập tham số K ({'Số cụm' if choice == 1 else 'Số láng giềng'}): "))
            if K >= 1:
                if choice == 1 and K > len(SAMPLE_DATA_KMEANS_FRUIT):
                    print(f"Cảnh báo: K ({K}) lớn hơn số điểm. Đặt lại K = 3.")
                    K = 3
                break
            else:
                print("K phải là số nguyên dương.")
        except ValueError:
            print("Vui lòng nhập số nguyên.")
            
    if choice == 1:
        # K-Means: Phân cụm các loại trái cây chưa rõ nhãn
        print("\n--- CHẠY K-MEANS (Tìm nhóm trái cây tự nhiên) ---")
        kmeans_clustering(SAMPLE_DATA_KMEANS_FRUIT, K)

    elif choice == 2:
        # K-NN: Dự đoán loại trái cây mới
        print("\n--- CHẠY K-NN (Phân loại: Táo hay Cam?) ---")
        
        # Lấy điểm mới cần phân loại
        while True:
            try:
                print("Nhập thông số trái cây mới cần phân loại:")
                weight = float(input("  Trọng lượng (gram): "))
                diameter = float(input("  Đường kính (cm): "))
                new_fruit = (weight, diameter)
                break
            except:
                print("Vui lòng nhập số hợp lệ.")
                
        print(f"Phân loại trái cây mới {new_fruit} với K = {K}...")
        knn_classify(SAMPLE_DATA_KNN_FRUIT, new_fruit, K)

if __name__ == "__main__":
    main_demo()