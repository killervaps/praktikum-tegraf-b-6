def lis_dynamic_programming(arr):
    if not arr:
        return 0, []

    n = len(arr)

    # dp[i] menyimpan panjang LIS yang berakhir di index i
    dp = [1] * n

    # parent[i] menyimpan index elemen sebelumnya dalam LIS
    parent = [-1] * n

    # Hitung panjang LIS untuk setiap posisi
    for i in range(1, n):
        for j in range(i):
            if arr[j] < arr[i] and dp[j] + 1 > dp[i]:
                dp[i] = dp[j] + 1
                parent[i] = j

    # Cari panjang maksimum dan index akhirnya
    max_length = max(dp)
    max_index = dp.index(max_length)

    # Rekonstruksi LIS dari parent
    lis = []
    current = max_index
    while current != -1:
        lis.append(arr[current])
        current = parent[current]

    lis.reverse()

    return max_length, lis


def lis_binary_search(arr):
    if not arr:
        return 0, []

    n = len(arr)

    # tails[i] adalah elemen terkecil yang mengakhiri subsequence dengan panjang i+1
    tails = []

    # parent dan index untuk rekonstruksi
    parent = [-1] * n
    tail_indices = []

    for i in range(n):
        # Binary search untuk menemukan posisi yang tepat
        left, right = 0, len(tails)

        while left < right:
            mid = (left + right) // 2
            if tails[mid] < arr[i]:
                left = mid + 1
            else:
                right = mid

        # Update parent
        if left > 0:
            parent[i] = tail_indices[left - 1]

        # Update tails
        if left < len(tails):
            tails[left] = arr[i]
            tail_indices[left] = i
        else:
            tails.append(arr[i])
            tail_indices.append(i)

    # Rekonstruksi LIS
    lis = []
    current = tail_indices[-1]
    while current != -1:
        lis.append(arr[current])
        current = parent[current]

    lis.reverse()

    return len(tails), lis

def print_all_lis(arr):
    if not arr:
        return []

    n = len(arr)
    dp = [1] * n

    # Hitung panjang LIS untuk setiap posisi
    for i in range(1, n):
        for j in range(i):
            if arr[j] < arr[i]:
                dp[i] = max(dp[i], dp[j] + 1)

    max_length = max(dp)

    # Fungsi rekursif untuk mencari semua LIS
    def find_all_lis(index, current_lis, current_length):
        if current_length == max_length:
            all_lis.append(current_lis[:])
            return

        for i in range(index, n):
            if dp[i] == current_length + 1:
                if not current_lis or arr[i] > current_lis[-1]:
                    current_lis.append(arr[i])
                    find_all_lis(i + 1, current_lis, current_length + 1)
                    current_lis.pop()

    all_lis = []
    find_all_lis(0, [], 0)

    return max_length, all_lis

def visualize_lis_tree(arr):
    print("Visualisasi Pencarian LIS:")
    print(f"Array input: {arr}")
    print()

    n = len(arr)
    dp = [1] * n

    # Hitung dp
    for i in range(1, n):
        for j in range(i):
            if arr[j] < arr[i]:
                dp[i] = max(dp[i], dp[j] + 1)

    max_length = max(dp)

    print(f"Panjang LIS maksimum: {max_length}")
    print()
    print("Detail untuk setiap elemen:")

    for i in range(n):
        print(f"Elemen:  {arr[i]: 2d} | Posisi: {i} | Panjang LIS berakhir disini: {dp[i]}")

    print()

def main():
    print("LONGEST INCREASING SUBSEQUENCE (LIS)")
    print("Tugas Praktikum - 2")

    # Data dari soal
    arr = [4, 1, 13, 7, 0, 2, 8, 11, 3]

    print(f"\nArray input: {arr}")
    print()

    # Metode 1: Dynamic Programming O(n^2)
    print("METODE 1: DYNAMIC PROGRAMMING O(n^2)")
    length_dp, lis_dp = lis_dynamic_programming(arr)
    print(f"Panjang LIS: {length_dp}")
    print(f"Salah satu LIS: {lis_dp}")
    print()

    # Metode 2: Binary Search O(n log n)
    print("METODE 2: BINARY SEARCH O(n log n)")
    length_bs, lis_bs = lis_binary_search(arr)
    print(f"Panjang LIS: {length_bs}")
    print(f"Salah satu LIS:  {lis_bs}")
    print()

    # Visualisasi detail
    print("VISUALISASI DETAIL")
    visualize_lis_tree(arr)

    # Semua kemungkinan LIS
    print("SEMUA KEMUNGKINAN LIS")
    max_len, all_lis = print_all_lis(arr)
    print(f"Jumlah LIS dengan panjang {max_len}: {len(all_lis)}")
    print()
    print("Daftar semua LIS:")
    for i, lis in enumerate(all_lis, 1):
        print(f"  {i}. {lis}")

if __name__ == "__main__":
    main()