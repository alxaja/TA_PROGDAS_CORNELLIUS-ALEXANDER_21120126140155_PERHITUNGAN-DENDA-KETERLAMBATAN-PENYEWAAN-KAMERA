# Identitas Kelompok:
# 1. Cornellius Alexander   (NIM: 21120126140155)
# 2. Hanan Athaulah         (NIM: 21120126140146)
# 3. Malia                  (NIM: 21120126130045)
# 4. Mohammad Ragil         (NIM: 21120126130089)
# Kelompok : 45
# Shift    : 7

# Matriks stok barang kantin shift pagi (Ordo 2x3)
# Baris 1: Makanan (Nasi, Roti, Mie)
# Baris 2: Minuman (Teh, Jeruk, Kopi)
stok_pagi = [
    [15, 20, 10],
    [30, 25, 40]
]

# Matriks stok barang kantin shift sore (Ordo 2x3)
stok_sore = [
    [10, 12, 15],
    [20, 18, 25]
]

# Membuat matriks kosong (Ordo 2x3) untuk menyimpan hasil penjumlahan
total_stok = [
    [0, 0, 0],
    [0, 0, 0]
]

# Melakukan operasi penjumlahan dua matriks menggunakan perulangan (nested loop)
for i in range(2):      # Perulangan untuk 2 baris
    for j in range(3):  # Perulangan untuk 3 kolom
        total_stok[i][j] = stok_pagi[i][j] + stok_sore[i][j]

# Menampilkan data ke layar
print("=== REKAP STOK BARANG KANTIN (ORDO 2x3) ===")

print("\nData Stok Shift Pagi:")
for baris in stok_pagi:
    print(baris)

print("\nData Stok Shift Sore:")
for baris in stok_sore:
    print(baris)

print("\nData Total Stok Keseluruhan (Hasil Penjumlahan):")
for baris in total_stok:
    print(baris)