# Identitas Kelompok:
# 1. Cornellius Alexander   (NIM: 21120126140155)
# 2. Hanan Athaulah         (NIM: 21120126140146)
# 3. Malia                  (NIM: 21120126130045)
# 4. Mohammad Ragil         (NIM: 21120126130089)
# Kelompok : 45
# Shift    : 7

# Array 1 dimensi
nama = ["Cornellius", "Hanan", "Malia", "Ragil"]
harga = [0, 0, 0, 0]
porsi = [0, 0, 0, 0]

total_harga = 0
total_porsi = 0

# Proses input
for i in range(4):
    harga[i] = int(input(f"Harga makanan {nama[i]} : "))
    porsi[i] = int(input(f"Jumlah porsi {nama[i]}  : "))
    print("")
    
    total_harga += (harga[i] * porsi[i])
    total_porsi += porsi[i]

# Output
rata_rata = total_harga / total_porsi

print("--- HASIL PERHITUNGAN ---")
print("Total harga belanjaan : Rp", total_harga)
print("Total seluruh porsi   :", total_porsi)
print("Rata-rata biaya/porsi : Rp", rata_rata)