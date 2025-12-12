# Praktikum - Teori Graf
## Identitas Anggota Kelompok
| Nomor        | Nama                          |
|--------------|--------------------------------|
|  5025231269  | Moh. Rafli Gusti Saputra  |
| 5025231273   | Valensio Arvin Putra Setiawan       |
| 5025231292   |  Muhammad Aditya Handrian |      

## File 1: no1.py - Permasalahan Knight's Tour

### Deskripsi
Implementasi permasalahan Knight's Tour menggunakan algoritma backtracking yang dioptimalkan dengan heuristik Warnsdorff. Program mencari urutan gerakan kuda catur pada papan catur sehingga kuda mengunjungi setiap kotak tepat satu kali.

### Alur Program

1. **Inisialisasi**: Class `KnightTourOptimized` menginisialisasi papan berukuran 8x8 dengan pola gerakan yang disimpan dalam array `move_x` dan `move_y`.

2. **Proses Penyelesaian**:
   - Method `solve_knight_tour(start_x, start_y, tour_type)` memulai proses penyelesaian
   - `solve_util_optimized()` menggunakan backtracking untuk mengeksplorasi kemungkinan gerakan
   - `count_unvisited_neighbors()` mengimplementasikan heuristik Warnsdorff dengan memprioritaskan kotak dengan akses gerakan selanjutnya yang lebih sedikit
   - Gerakan valid diurutkan berdasarkan aksesibilitas sebelum eksplorasi

3. **Tipe Tur**:
   - **Open Tour**: Kuda berakhir di kotak manapun setelah mengunjungi semua kotak
   - **Closed Tour**: Kuda dapat kembali ke posisi awal setelah mengunjungi semua kotak
   - Method `is_valid_move_to_start()` memvalidasi penyelesaian closed tour

4. **Visualisasi**: 
   - `visualize_matplotlib()` menghasilkan representasi grafis menggunakan matplotlib
   - Menggambar papan dengan `patches.Rectangle`
   - Menampilkan jalur pergerakan dengan panah `FancyArrowPatch`
   - Menandai posisi awal (lingkaran hijau) dan posisi akhir (kotak merah)

5. **Strategi Eksekusi**:
   - Open tour dimulai dari posisi (0,0)
   - Closed tour mencoba beberapa posisi awal yang didefinisikan dalam `find_best_starting_position()`
   - Termasuk mekanisme timeout untuk mencegah komputasi berlebihan

### Output
- Output konsol menampilkan papan dengan nomor urut gerakan
- File PNG: `knight_tour_open.png` dan `knight_tour_closed.png`

---

## File 2: no2.py - Longest Increasing Subsequence (LIS)

### Deskripsi
Implementasi permasalahan Longest Increasing Subsequence menggunakan dua algoritma berbeda: Dynamic Programming dan pendekatan Binary Search.

### Alur Program

1. **Array Input**: `arr = [4, 1, 13, 7, 0, 2, 8, 11, 3]`

2. **Metode 1 - Dynamic Programming O(n²)**:
   - Fungsi `lis_dynamic_programming(arr)` menggunakan array `dp[i]` untuk menyimpan panjang LIS yang berakhir di indeks i
   - Array `parent[i]` melacak indeks elemen sebelumnya untuk rekonstruksi urutan
   - Loop bersarang membandingkan setiap elemen dengan semua elemen sebelumnya
   - LIS direkonstruksi dengan backtracking melalui array parent

3. **Metode 2 - Binary Search O(n log n)**:
   - Fungsi `lis_binary_search(arr)` memelihara array `tails`
   - `tails[i]` menyimpan elemen terkecil yang mengakhiri subsequence dengan panjang i+1
   - Menggunakan binary search untuk menemukan posisi penyisipan setiap elemen
   - Kompleksitas waktu lebih efisien melalui pencarian yang dioptimalkan

4. **Mencari Semua Urutan LIS**:
   - Fungsi `print_all_lis()` menggunakan pendekatan rekursif
   - `find_all_lis()` mengeksplorasi semua jalur yang membentuk subsequence dengan panjang maksimum
   - Mengembalikan semua urutan LIS unik dengan panjang maksimum

5. **Visualisasi**:
   - `visualize_lis_tree()` menampilkan rincian lengkap
   - Menampilkan setiap elemen dengan posisinya dan panjang LIS maksimum yang berakhir pada posisi tersebut
   - Memberikan wawasan tentang konstruksi tabel DP

### Output
- Panjang LIS dari kedua metode
- Satu contoh LIS dari setiap metode
- Daftar lengkap semua kemungkinan urutan LIS
- Analisis detail per elemen

---

## Persyaratan

```
matplotlib
```

## Eksekusi

Jalankan setiap file secara independen:
```
python no1.py
python no2.py
```
