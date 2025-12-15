import heapq # Sử dụng Priority Queue (min-heap) cho Open List
import math
import time

# === 1. CLASS NODE (TRẠNG THÁI) ===
# Định nghĩa một Node (vị trí) trên bản đồ
class Node:
    def __init__(self, x, y):
        """
        Đại diện cho một trạng thái (vị trí) trên lưới tìm kiếm.
        
        Node này lưu trữ:
        - Tọa độ (x, y)
        - Chi phí g: Chi phí thực tế từ Start.
        - Chi phí h: Chi phí ước tính (Heuristic) đến Goal.
        - Chi phí f: Hàm đánh giá (f = g + h hoặc f = h).
        - parent: Node cha dùng để truy vết đường đi.
        """
        # Tọa độ (x, y) trên lưới
        self.x = x
        self.y = y
        
        # Chi phí
        self.g = float('inf')  # Chi phí từ Start đến Node này
        self.h = 0.0           # Chi phí ước tính (Heuristic) từ Node này đến Goal
        self.f = float('inf')  # Hàm đánh giá f = g + h
        
        self.parent = None     # Node cha (dùng để truy vết đường đi)

    # Quan trọng: Định nghĩa cách so sánh các Node
    # Priority Queue sẽ so sánh Node dựa trên giá trị f (f nhỏ hơn là ưu tiên hơn)
    def __lt__(self, other):
        return self.f < other.f

    # Định nghĩa cách hash để lưu trữ trong Closed Set
    def __hash__(self):
        return hash((self.x, self.y))

    # Định nghĩa so sánh bằng (Equal)
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    # Định nghĩa biểu diễn Node
    def __repr__(self):
        return f"({self.x}, {self.y}) f={self.f:.2f} g={self.g:.2f} h={self.h:.2f}"

# === 2. CÁC HÀM HEURISTIC (THÔNG SỐ ĐỘNG 1) ===
def manhattan_distance(node1, node2):
    """Tính khoảng cách Manhattan (chỉ đi ngang/dọc)"""
    return abs(node1.x - node2.x) + abs(node1.y - node2.y)

def euclidean_distance(node1, node2):
    """Tính khoảng cách Euclidean (đường chim bay)"""
    return math.sqrt((node1.x - node2.x)**2 + (node1.y - node2.y)**2)

# === 3. CLASS A_STAR_SOLVER (BỘ GIẢI QUYẾT) ===
class AStarSolver:
    # 8 hướng di chuyển (ngang, dọc, chéo) - chi phí 1.0 cho ngang/dọc, 1.414 cho chéo
    # Nếu chỉ cho phép ngang/dọc, chỉ cần 4 cặp (0, 1), (0, -1), (1, 0), (-1, 0)
    DIRECTIONS = [
        (0, 1, 1.0), (0, -1, 1.0), (1, 0, 1.0), (-1, 0, 1.0), # Ngang/Dọc
        # (1, 1, 1.414), (1, -1, 1.414), (-1, 1, 1.414), (-1, -1, 1.414) # Chéo (Nếu có)
    ]

    def __init__(self, R, C):
        """
        Bộ giải quyết A* và AKT.
        Khởi tạo kích thước lưới (R, C) và ma trận vật cản (grid).
        """
        self.R = R  # Số hàng
        self.C = C  # Số cột
        # Ma trận vật cản: 0 = có thể đi, 1 = vật cản (Được tạo ngẫu nhiên trong hàm solve)
        self.grid = [[0 for _ in range(C)] for _ in range(R)]

    def _is_valid(self, x, y):
        """Kiểm tra tọa độ có hợp lệ và không phải vật cản không"""
        return 0 <= x < self.R and 0 <= y < self.C and self.grid[x][y] == 0

    def _get_heuristic_func(self, heuristic_type):
        """Chọn hàm Heuristic dựa trên input người dùng"""
        if heuristic_type == 1:
            return manhattan_distance
        elif heuristic_type == 2:
            return euclidean_distance
        else:
            raise ValueError("Loại Heuristic không hợp lệ. Chọn 1 (Manhattan) hoặc 2 (Euclidean).")

    def _reconstruct_path(self, goal_node):
        """Truy vết ngược từ Goal về Start để lấy đường đi"""
        path = []
        current = goal_node
        while current:
            path.append((current.x, current.y))
            current = current.parent
        return path[::-1] # Đảo ngược lại để có thứ tự Start -> Goal

    def solve(self, start_pos, goal_pos, algo_type, heuristic_type):
        """
        Hàm giải chính cho A* và AKT.
        algo_type: 1 (A*), 2 (AKT)
        heuristic_type: 1 (Manhattan), 2 (Euclidean)
        """
        start_time = time.time()
        
        # 1. Thiết lập Start và Goal Node
        start_node = Node(start_pos[0], start_pos[1])
        goal_node = Node(goal_pos[0], goal_pos[1])

        # 2. Chọn Heuristic
        heuristic_func = self._get_heuristic_func(heuristic_type)

        # 3. Khởi tạo
        start_node.g = 0
        start_node.h = heuristic_func(start_node, goal_node)

        # A* sử dụng f = g + h, AKT sử dụng f = h (g = 0)
        if algo_type == 1: # A*
            start_node.f = start_node.g + start_node.h
        elif algo_type == 2: # AKT (Best-First Search)
            start_node.f = start_node.h
            
        # Open List: Priority Queue (heap)
        open_list = [start_node]
        # Closed Set: Dùng set để kiểm tra node đã được duyệt nhanh hơn
        closed_set = set()
        # Dictionary để lưu trữ các node đã khởi tạo (key: (x, y))
        node_map = {(start_node.x, start_node.y): start_node} 
        
        path_found = False

        # 4. Vòng lặp tìm kiếm
        while open_list:
            current = heapq.heappop(open_list)
            
            # Nếu đã tìm thấy Goal
            if current == goal_node:
                path_found = True
                break

            if current in closed_set:
                continue

            closed_set.add(current)
            
            # 5. Mở rộng các Node lân cận
            for dx, dy, cost in self.DIRECTIONS:
                neighbor_x, neighbor_y = current.x + dx, current.y + dy

                # Kiểm tra tính hợp lệ
                if not self._is_valid(neighbor_x, neighbor_y):
                    continue
                
                # Lấy hoặc tạo Node lân cận
                neighbor_pos = (neighbor_x, neighbor_y)
                if neighbor_pos not in node_map:
                    neighbor = Node(neighbor_x, neighbor_y)
                    node_map[neighbor_pos] = neighbor
                else:
                    neighbor = node_map[neighbor_pos]

                # Tính chi phí mới (g_new)
                g_new = current.g + cost
                
                # Nếu tìm thấy đường đi ngắn hơn
                if g_new < neighbor.g:
                    neighbor.parent = current
                    neighbor.g = g_new
                    neighbor.h = heuristic_func(neighbor, goal_node)
                    
                    if algo_type == 1: # A*
                        neighbor.f = neighbor.g + neighbor.h
                    elif algo_type == 2: # AKT
                        neighbor.f = neighbor.h # Chỉ xét h(n)
                        
                    # Thêm vào Open List (hoặc cập nhật nếu đã có)
                    if neighbor not in closed_set:
                        heapq.heappush(open_list, neighbor)

        end_time = time.time()
        
        # 6. Kết quả
        if path_found:
            path = self._reconstruct_path(current)
            return {
                "path": path,
                "cost": current.g,
                "nodes_searched": len(closed_set),
                "time_taken": end_time - start_time,
                "algo": "A*" if algo_type == 1 else "AKT (Best-First Search)",
                "heuristic": "Manhattan" if heuristic_type == 1 else "Euclidean"
            }
        else:
            return {
                "path": None,
                "cost": float('inf'),
                "nodes_searched": len(closed_set),
                "time_taken": end_time - start_time,
                "algo": "A*" if algo_type == 1 else "AKT (Best-First Search)",
                "heuristic": "Manhattan" if heuristic_type == 1 else "Euclidean"
            }

# === 4. HÀM CHẠY DEMO (GIAO DIỆN CONSOLE) ===
def run_demo():
    print("==============================================")
    print("  DEMO THUẬT TOÁN TÌM KIẾM A* VÀ AKT (BEST-FIRST)")
    print("==============================================")
    
    # -----------------------------------------------------------------
    # SỬA LỖI: KHỞI TẠO TẤT CẢ CÁC BIẾN CẦN INPUT TRƯỚC VÒNG LẶP
    # -----------------------------------------------------------------
    R = 0
    C = 0
    start_pos = (0, 0)
    goal_pos = (0, 0)
    algo_type = 1
    heuristic_type = 1
    
    # 1. Lấy Kích thước Bản đồ (Tham số động 2)
    while True:
        try:
            R = int(input("Nhập Số hàng (R, ví dụ 10): "))
            C = int(input("Nhập Số cột (C, ví dụ 10): "))
            if R > 0 and C > 0:
                break
            else:
                print("Kích thước phải là số dương.")
        except ValueError:
            print("Vui lòng nhập số nguyên.")
            
    # 2. Lấy Tọa độ Start/Goal (Tham số động 3)
    while True:
        try:
            xs = int(input(f"Nhập Tọa độ Start X (0 đến {R-1}): "))
            ys = int(input(f"Nhập Tọa độ Start Y (0 đến {C-1}): "))
            
            xg = int(input(f"Nhập Tọa độ Goal X (0 đến {R-1}): "))
            yg = int(input(f"Nhập Tọa độ Goal Y (0 đến {C-1}): "))
            
            # Gán giá trị sau khi kiểm tra hợp lệ
            start_pos = (xs, ys)
            goal_pos = (xg, yg)
            
            if 0 <= xs < R and 0 <= ys < C and 0 <= xg < R and 0 <= yg < C:
                break
            else:
                print("Tọa độ nằm ngoài phạm vi bản đồ.")
        except ValueError:
            print("Vui lòng nhập số nguyên.")

    # 3. Lựa chọn Thuật toán (Tham số động 4)
    while True:
        try:
            algo_type = int(input("Chọn Thuật toán (1: A*, 2: AKT/Best-First Search): "))
            if algo_type in [1, 2]:
                break
            else:
                print("Vui lòng chọn 1 hoặc 2.")
        except ValueError:
            print("Vui lòng nhập số nguyên.")

    # 4. Lựa chọn Heuristic (Tham số động 5)
    while True:
        try:
            heuristic_type = int(input("Chọn Heuristic (1: Manhattan, 2: Euclidean): "))
            if heuristic_type in [1, 2]:
                break
            else:
                print("Vui lòng chọn 1 hoặc 2.")
        except ValueError:
            print("Vui lòng nhập số nguyên.")

    # --- Thực hiện Giải quyết ---
    # Dòng này giờ đã an toàn
    solver = AStarSolver(R, C)
    
    # NOTE: Hiện tại code chưa thêm vật cản, em có thể thêm vật cản ngẫu nhiên
    # hoặc hardcode vật cản ở đây (ví dụ: solver.grid[5][5] = 1)
    
    print("\n--- BẮT ĐẦU TÌM KIẾM ---")
    
    # Chạy thuật toán
    results = solver.solve(start_pos, goal_pos, algo_type, heuristic_type)
    
    # --- In Kết quả Demo ---
    print("\n==============================================")
    print("             KẾT QUẢ DEMO")
    print("==============================================")
    print(f"Thuật toán:        {results['algo']}")
    print(f"Heuristic sử dụng: {results['heuristic']}")
    print(f"Start: {start_pos}, Goal: {goal_pos}")
    print(f"Bản đồ: {R}x{C}")
    print("----------------------------------------------")
    
    if results["path"]:
        # Phần in Chi phí và Hiệu suất đã được khôi phục
        print(f"Đường đi tìm được (Chi phí G): {results['cost']:.2f}")
        print(f"Tổng số Node đã duyệt: {results['nodes_searched']}")
        print(f"Thời gian tìm kiếm: {results['time_taken']:.6f} giây")
        print("Đường đi (Dài):", results["path"])
        
        # In bản đồ để dễ hình dung
        print("\n--- Bản đồ Đường đi ---")
        
        # 1. Khởi tạo bản đồ trống với ký tự '.'
        R = solver.R
        C = solver.C
        map_display = [['.' for _ in range(C)] for _ in range(R)] 
        
        # 2. Đánh dấu đường đi
        for r, c in results["path"]:
            map_display[r][c] = '*' # Đánh dấu đường đi
        
        # 3. Đánh dấu Start và Goal
        start_r, start_c = start_pos
        goal_r, goal_c = goal_pos
        
        map_display[start_r][start_c] = 'S' # Start
        map_display[goal_r][goal_c] = 'G' # Goal

        # 4. In bản đồ ra console
        for row in map_display:
            print(' '.join(row))
            
    else:
        print("KHÔNG tìm thấy đường đi!")
        print(f"Tổng số Node đã duyệt: {results['nodes_searched']}")
        print(f"Thời gian tìm kiếm: {results['time_taken']:.6f} giây")

if __name__ == "__main__":
    run_demo()