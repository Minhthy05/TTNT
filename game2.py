import math
import time
import sys
import copy


# === 1. THIẾT LẬP THAM SỐ TOÀN CỤC ===
PLAYER_X = 'X' # AI (Maximizing Player)
PLAYER_O = 'O' # Người chơi (Minimizing Player)
EMPTY = '.'
SCORE_WIN = 1000 # Điểm cho trạng thái thắng (Rất cao để đảm bảo AI ưu tiên thắng)
SCORE_LOSE = -1000 # Điểm cho trạng thái thua (Rất thấp để đảm bảo AI tránh thua)
SCORE_DRAW = 0 # Điểm cho trạng thái hòa

# === 2. CLASS GAME (QUẢN LÝ TRẠNG THÁI VÀ LUẬT CHƠI) ===
class Game:
    def __init__(self, size=3, K=3):
        """Khởi tạo trạng thái bàn cờ và luật chơi."""
        self.size = size
        self.K = K # K là tham số động, xác định luật thắng (ví dụ: K=3, K=4)
        self.board = [[EMPTY for _ in range(size)] for _ in range(size)]
        self.moves_made = 0 
        self.current_player = PLAYER_X # 'X' luôn là người bắt đầu

    def display_board(self):
        print("\n  " + " ".join(str(i) for i in range(self.size)))
        for r in range(self.size):
            print(f"{r} " + " ".join(self.board[r]))
        print("-" * (self.size * 2 + 2))

    def get_possible_moves(self):
        """Trả về danh sách các nước đi hợp lệ (tọa độ r, c của ô trống)"""
        moves = []
        for r in range(self.size):
            for c in range(self.size):
                if self.board[r][c] == EMPTY:
                    moves.append((r, c))
        return moves

    def make_move(self, r, c, player):
        """Thực hiện một nước đi trên bàn cờ"""
        # Kiểm tra tọa độ hợp lệ
        if 0 <= r < self.size and 0 <= c < self.size and self.board[r][c] == EMPTY:
            self.board[r][c] = player
            self.moves_made += 1
            return True
        return False # Trả về False nếu tọa độ không hợp lệ hoặc ô đã có
    
    def check_win(self, player):
        """Kiểm tra thắng: K ô liên tiếp (ngang, dọc, chéo) trên bàn cờ N x N"""
        
        # Hàm kiểm tra K ô liên tiếp theo một hướng (dr, dc) từ ô (r, c)
        def check_direction(r, c, dr, dc):
            for i in range(self.K):
                nr, nc = r + i * dr, c + i * dc
                # Kiểm tra ngoài biên hoặc không phải người chơi đó
                if not (0 <= nr < self.size and 0 <= nc < self.size) or self.board[nr][nc] != player:
                    return False
            return True

        # Duyệt qua từng ô để kiểm tra K ô liên tiếp
        for r in range(self.size):
            for c in range(self.size):
                if self.board[r][c] == player:
                    # Các hướng
                    directions = [
                        (0, 1),   # Ngang (sang phải)
                        (1, 0),   # Dọc (xuống dưới)
                        (1, 1),   # Chéo chính (xuống phải)
                        (1, -1)   # Chéo phụ (xuống trái)
                    ]
                    
                    for dr, dc in directions:
                        if check_direction(r, c, dr, dc):
                            return True
        return False

    def is_terminal(self):
        """Kiểm tra trạng thái kết thúc (Thắng, Thua, hoặc Hòa)"""
        if self.check_win(PLAYER_X) or self.check_win(PLAYER_O):
            return True
        if not self.get_possible_moves():
            return True # Hòa
        return False # Nếu không thắng/thua và vẫn còn ô trống, trò chơi tiếp tục.
    
    def get_score(self):#hàm đánh giá trạng thái 
        if self.check_win(PLAYER_X):
            return SCORE_WIN # AI (X) thắng
        if self.check_win(PLAYER_O):
            return SCORE_LOSE # Người chơi (O) thắng
        return SCORE_DRAW # Hòa hoặc chưa kết thúc (không phải trạng thái terminal)

    def toggle_player(self):
        """Chuyển lượt người chơi hiện tại (luôn xảy ra sau khi một nước đi hợp lệ được thực hiện)"""
        if self.current_player == PLAYER_X:
            self.current_player = PLAYER_O
        else:
            self.current_player = PLAYER_X

# === 3. CLASS MINIMAX (LOGIC AI) ===
class MinimaxSolver:
    def __init__(self):
        self.nodes_searched = 0 

    def minimax_alpha_beta(self, game_state, depth, alpha, beta, is_maximizing, use_alpha_beta):
        """
        Thuật toán Minimax có/không có cắt tỉa Alpha-Beta.
        is_maximizing: True nếu là lượt AI (X), False nếu là lượt Người chơi (O).
        use_alpha_beta: Tham số động điều khiển tính năng cắt tỉa.
        """
        self.nodes_searched += 1

        # 1. Base Case (Điểm dừng của Đệ quy)
        if game_state.is_terminal() or depth == 0:
            # Nếu trò chơi kết thúc hoặc đạt đến độ sâu tìm kiếm, trả về điểm đánh giá.
            return game_state.get_score()

        if is_maximizing: # Lượt của AI (PLAYER_X) - Cố gắng tối đa hóa điểm số
            max_eval = -math.inf
            
            for r, c in game_state.get_possible_moves():
                new_game = copy.deepcopy(game_state)
                new_game.make_move(r, c, PLAYER_X)

                # Gọi đệ quy cho lượt của người chơi (Minimizing Player)
                eval = self.minimax_alpha_beta(new_game, depth - 1, alpha, beta, False, use_alpha_beta)
                max_eval = max(max_eval, eval)
                
                # --- LOGIC CẮT TỈA ALPHA-BETA (TỐI ƯU HÓA) ---
                if use_alpha_beta:
                    # Cập nhật Alpha (Giá trị tốt nhất MAX tìm được cho đến nay)
                    alpha = max(alpha, max_eval) 
                    
                    # Nếu beta <= alpha, ta cắt tỉa vì MIN sẽ không bao giờ chọn nhánh này.
                    if beta <= alpha:
                        return max_eval
            return max_eval
        
        else: # Lượt của Người chơi (PLAYER_O) - Cố gắng tối thiểu hóa điểm số
            min_eval = math.inf
            
            for r, c in game_state.get_possible_moves():
                new_game = copy.deepcopy(game_state)
                new_game.make_move(r, c, PLAYER_O)
                
                # Gọi đệ quy cho lượt của AI (Maximizing Player)
                eval = self.minimax_alpha_beta(new_game, depth - 1, alpha, beta, True, use_alpha_beta)
                min_eval = min(min_eval, eval)

                # --- LOGIC CẮT TỈA ALPHA-BETA (TỐI ƯU HÓA) ---
                if use_alpha_beta:
                    # Cập nhật Beta (Giá trị tốt nhất MIN tìm được cho đến nay)
                    beta = min(beta, min_eval) 
                    
                    # Nếu beta <= alpha, ta cắt tỉa vì MAX sẽ không bao giờ chọn nhánh này.
                    if beta <= alpha:
                        return min_eval
            return min_eval

    def find_best_move(self, game_state, depth, use_alpha_beta):
        """Tìm nước đi tốt nhất cho AI (PLAYER_X). Khởi động Minimax cho tất cả các nước đi cấp 1."""
        self.nodes_searched = 0
        best_eval = -math.inf
        best_move = None
        
        start_time = time.time()
        
        # Duyệt qua tất cả nước đi có thể (Root Node)
        for r, c in game_state.get_possible_moves():
            new_game = copy.deepcopy(game_state)
            new_game.make_move(r, c, PLAYER_X)
            
            # Gọi hàm Minimax/Alpha-Beta (bắt đầu từ Min-level)
            current_eval = self.minimax_alpha_beta(
                new_game, 
                depth - 1, 
                -math.inf, 
                math.inf, 
                False, 
                use_alpha_beta
            )
            
            # Chọn nước đi có điểm đánh giá cao nhất
            if current_eval > best_eval:
                best_eval = current_eval
                best_move = (r, c)
                
        time_taken = time.time() - start_time
        
        return best_move, best_eval, self.nodes_searched, time_taken


# === 4. HÀM CHẠY DEMO (GIAO DIỆN CONSOLE) ===
def run_interactive_demo():
    print("==============================================")
    print("  DEMO MINIMAX VÀ CẮT TỈA ALPHA-BETA (CỜ CARO N x N)")
    print("==============================================")
    
    # 1. Lấy Thông số Động: Kích thước Bàn cờ N
    while True:
        try:
            size = int(input("Nhập Kích thước Bàn cờ N (ví dụ: 3, 4, 5): "))
            if size >= 3:
                break
            else:
                print("Kích thước tối thiểu là 3x3.")
        except ValueError:
            print("Vui lòng nhập số nguyên.")

    # 2. Lấy Thông số Động: Luật thắng K (Thắng K ô liên tiếp)
    K_max = min(size, 5) # Luật thắng tối đa là 5, hoặc bằng N nếu N<5
    while True:
        try:
            K_input = int(input(f"Nhập Số ô liên tiếp để thắng K (Thường là 3 hoặc 4, tối đa {K_max}): "))
            if 3 <= K_input <= K_max:
                K = K_input
                break
            else:
                print(f"Luật thắng K phải nằm trong khoảng [3, {K_max}].")
        except ValueError:
            print("Vui lòng nhập số nguyên.")
            
    # 3. Lấy Thông số Động: Độ sâu tìm kiếm (Depth)
    while True:
        try:
            depth = int(input("Nhập Độ sâu tìm kiếm (Depth, ví dụ: 3, 5): "))
            if depth >= 1:
                break
            else:
                print("Độ sâu phải là số nguyên dương.")
        except ValueError:
            print("Vui lòng nhập số nguyên.")
            
    # 4. Lấy Tùy chọn Cắt tỉa Alpha-Beta
    while True:
        use_alpha_beta_str = input("Bật Cắt tỉa Alpha-Beta? (Y/N): ").upper()
        if use_alpha_beta_str in ['Y', 'N']:
            use_alpha_beta = (use_alpha_beta_str == 'Y')
            break
        else:
            print("Vui lòng nhập Y hoặc N.")

    game = Game(size=size, K=K) 
    solver = MinimaxSolver()
    
    print(f"\nAI (X) đấu với Người (O). Bàn cờ: {size}x{size}, Thắng {K} ô. Depth={depth}. Alpha-Beta: {'Bật' if use_alpha_beta else 'Tắt'}.")
    print("\n--- BẮT ĐẦU TRÒ CHƠI ---")

    while not game.is_terminal():
        game.display_board()

        if game.current_player == PLAYER_O: # Lượt Người chơi (O)
            while True:
                try:
                    r, c = map(int, input(f"Lượt {PLAYER_O}: Nhập tọa độ (hàng, cột): ").split())
                    if game.make_move(r, c, PLAYER_O):
                        game.toggle_player() 
                        break
                    else:
                        print("Ô đã có hoặc tọa độ không hợp lệ. Thử lại.")
                except:
                    print("Lỗi định dạng. Vui lòng nhập 2 số nguyên (ví dụ: 1 0).")
        
        elif game.current_player == PLAYER_X: # Lượt AI (X)
            print("AI đang tính toán...")
            # Gọi thuật toán Minimax/Alpha-Beta
            move, eval_score, nodes_searched, time_taken = solver.find_best_move(game, depth, use_alpha_beta)
            
            if move:
                game.make_move(move[0], move[1], PLAYER_X)
                print(f"AI đi: {move}")
                print(f"| Đánh giá nước đi: {eval_score}")
                print(f"| Node đã duyệt: {nodes_searched}")
                print(f"| Thời gian tính: {time_taken:.4f} giây")
                game.toggle_player()
            else:
                break 

    # --- KẾT QUẢ CUỐI CÙNG ---
    game.display_board()
    
    if game.check_win(PLAYER_X):
        print("\n=== AI (X) THẮNG! ===")
    elif game.check_win(PLAYER_O):
        print("\n=== BẠN (O) THẮNG! ===")
    else:
        print("\n=== TRÒ CHƠI HÒA! ===")

if __name__ == "__main__":
    run_interactive_demo()