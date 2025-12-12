import time
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib. patches import FancyArrowPatch

class KnightTourOptimized:
    def __init__(self, board_size=8):
        self.board_size = board_size
        self.board = [[-1 for _ in range(board_size)] for _ in range(board_size)]

        # Gerakan kuda catur
        self.move_x = [2, 1, -1, -2, -2, -1, 1, 2]
        self.move_y = [1, 2, 2, 1, -1, -2, -2, -1]
        self.solution_found = False

    def is_safe(self, x, y):
        return (0 <= x < self. board_size and
                0 <= y < self.board_size and
                self.board[x][y] == -1)

    def count_unvisited_neighbors(self, x, y):
        #Warnsdorff's heuristic: hitung jumlah gerakan valid dari posisi ini
        count = 0
        for i in range(8):
            next_x = x + self. move_x[i]
            next_y = y + self. move_y[i]
            if self.is_safe(next_x, next_y):
                count += 1
        return count

    def solve_util_optimized(self, curr_x, curr_y, move_count, tour_type):
        #Backtracking dengan Warnsdorff's heuristic

        if move_count == self.board_size ** 2:
            if tour_type == "closed":
                return self.is_valid_move_to_start(curr_x, curr_y)
            return True

        # Dapatkan semua gerakan yang valid dengan prioritas
        next_moves = []
        for i in range(8):
            next_x = curr_x + self.move_x[i]
            next_y = curr_y + self.move_y[i]

            if self.is_safe(next_x, next_y):
                # Warnsdorff:  prioritaskan kotak dengan akses paling sedikit
                accessibility = self.count_unvisited_neighbors(next_x, next_y)
                next_moves.append((accessibility, next_x, next_y, i))

        # Sort berdasarkan accessibility (lebih kecil lebih dulu)
        next_moves. sort()

        for _, next_x, next_y, _ in next_moves:
            self.board[next_x][next_y] = move_count

            if self.solve_util_optimized(next_x, next_y, move_count + 1, tour_type):
                return True

            # Backtrack
            self.board[next_x][next_y] = -1

        return False

    def is_valid_move_to_start(self, curr_x, curr_y, start_x=None, start_y=None):
        #Cek apakah bisa kembali ke posisi awal
        if start_x is None:
            start_x, start_y = 0, 0
            # Cari posisi awal (move 0)
            for i in range(self.board_size):
                for j in range(self.board_size):
                    if self. board[i][j] == 0:
                        start_x, start_y = i, j
                        break

        for i in range(8):
            if curr_x + self. move_x[i] == start_x and curr_y + self.move_y[i] == start_y:
                return True
        return False

    def solve_knight_tour(self, start_x=0, start_y=0, tour_type="open", timeout=None):
        self.board = [[-1 for _ in range(self.board_size)] for _ in range(self.board_size)]
        self.board[start_x][start_y] = 0
        self. solution_found = False

        start_time = time.time()

        result = self.solve_util_optimized(start_x, start_y, 1, tour_type)

        elapsed_time = time.time() - start_time

        if timeout and elapsed_time > timeout:
            return False, elapsed_time

        return result, elapsed_time

    def print_board(self):
        print("\nRute Knight's Tour:")
        for row in self.board:
            for cell in row:
                print(f"{cell: 3d}", end="")
            print()

    def get_path(self):
        path = [None] * (self.board_size ** 2)
        for i in range(self.board_size):
            for j in range(self.board_size):
                if self.board[i][j] != -1:
                    path[self.board[i][j]] = (i, j)
        return path

    def visualize_matplotlib(self, tour_type="open", save_file=None):
        fig, ax = plt.subplots(figsize=(10, 10))

        # Gambar kotak-kotak bergaris
        for i in range(self. board_size):
            for j in range(self.board_size):
                # Gambar kotak putih dengan garis hitam
                rect = patches.Rectangle((j, i), 1, 1,
                                         linewidth=2,
                                         edgecolor='black',
                                         facecolor='white')
                ax.add_patch(rect)

        # Dapatkan jalur pergerakan
        path = self. get_path()

        # Gambar garis jalur pergerakan
        for idx in range(len(path) - 1):
            if path[idx] and path[idx + 1]:
                y1, x1 = path[idx]
                y2, x2 = path[idx + 1]

                # Konversi ke koordinat tengah kotak
                x1_center = x1 + 0.5
                y1_center = y1 + 0.5
                x2_center = x2 + 0.5
                y2_center = y2 + 0.5

                # Gambar garis dengan panah
                arrow = FancyArrowPatch(
                    (x1_center, y1_center),
                    (x2_center, y2_center),
                    arrowstyle='->',
                    mutation_scale=20,
                    linewidth=1.5,
                    color='blue',
                    alpha=0.6,
                    zorder=2
                )
                ax.add_patch(arrow)

        # Jika closed tour, tambahkan garis kembali ke awal
        if tour_type == "closed" and path[0] and path[-1]:
            y1, x1 = path[-1]
            y2, x2 = path[0]
            x1_center = x1 + 0.5
            y1_center = y1 + 0.5
            x2_center = x2 + 0.5
            y2_center = y2 + 0.5

            arrow = FancyArrowPatch(
                (x1_center, y1_center),
                (x2_center, y2_center),
                arrowstyle='->',
                mutation_scale=20,
                linewidth=2,
                color='red',
                linestyle='--',
                alpha=0.7,
                zorder=2
            )
            ax.add_patch(arrow)

        # Tandai posisi awal (hijau) dan akhir (merah)
        if path[0]:
            y_start, x_start = path[0]
            ax.plot(x_start + 0.5, y_start + 0.5, 'go',
                   markersize=15, label='Start', zorder=3)

        if path[-1]:
            y_end, x_end = path[-1]
            ax. plot(x_end + 0.5, y_end + 0.5, 'rs',
                   markersize=15, label='End', zorder=3)

        # Setting plot
        ax.set_xlim(0, self.board_size)
        ax.set_ylim(0, self. board_size)
        ax.set_aspect('equal')
        ax.invert_yaxis()  # Agar (0,0) di kiri atas

        # Hilangkan ticks
        ax.set_xticks(range(self. board_size + 1))
        ax.set_yticks(range(self. board_size + 1))
        ax.set_xticklabels([])
        ax.set_yticklabels([])

        # Judul dan legend
        ax.set_title(f"Knight's Tour - {tour_type.upper()} TOUR\n{self.board_size}x{self. board_size} Board",
                    fontsize=16, fontweight='bold', pad=20)
        ax.legend(loc='upper left', bbox_to_anchor=(1.02, 1), fontsize=12)

        plt.tight_layout()

        # Simpan file jika diminta
        if save_file:
            plt.savefig(save_file, dpi=300, bbox_inches='tight')
            print(f"\nGambar disimpan ke:  {save_file}")

        plt.show()


def find_best_starting_position():
    good_positions = [
        (1, 2), (2, 1), (1, 4), (2, 5),
        (3, 2), (4, 1), (5, 2), (6, 1)
    ]
    return good_positions


def main():
    print("Tugas Praktikum - The Knight's Tour Problem")

    knight = KnightTourOptimized(board_size=8)

    # 1. OPEN TOUR
    print("BAGIAN A: OPEN TOUR (Mengakhiri perjalanan di sembarang kotak)")

    success, elapsed = knight.solve_knight_tour(0, 0, "open")

    if success:
        knight.print_board()

        # Tampilkan visualisasi
        knight.visualize_matplotlib("open", save_file="knight_tour_open.png")
    else:
        print("Gagal menemukan solusi")

    # 2. CLOSED TOUR
    print("BAGIAN B:  CLOSED TOUR (Mengakhiri dengan bisa kembali ke awal)")
    print("\nMencoba beberapa posisi awal yang optimal.. .\n")

    best_positions = find_best_starting_position()

    for idx, (start_x, start_y) in enumerate(best_positions, 1):
        print(f"Percobaan #{idx}: Posisi awal ({start_x}, {start_y})...", end="", flush=True)

        success, elapsed = knight.solve_knight_tour(start_x, start_y, "closed", timeout=300)

        if success:
            knight.print_board()

            # Tampilkan visualisasi
            knight.visualize_matplotlib("closed", save_file="knight_tour_closed.png")
            break
        else:
            print(f"Gagal (Waktu: {elapsed:.2f} detik)")

        # Beri opsi untuk lanjut atau stop
        if idx == 3:
            user_input = input("\nSudah 3 percobaan.  Lanjut mencoba posisi lain? (y/n): ")
            if user_input. lower() != 'y':
                print("\nProgram dihentikan oleh user.")
                break
    else:
        if not success:
            print("\nClosed tour tidak ditemukan dari semua posisi yang dicoba")
            print("Catatan: Closed tour sangat langka dan membutuhkan waktu komputasi lama")

if __name__ == "__main__":
    main()