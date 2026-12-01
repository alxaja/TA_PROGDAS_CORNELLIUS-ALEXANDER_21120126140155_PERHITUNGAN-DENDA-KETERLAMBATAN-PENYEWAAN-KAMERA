# 1. Function non-return tanpa parameter
def sapa():
    print("Program Dimulai")

# 2. Function return dengan parameter
def tambah_poin(nilai):
    return nilai + 10

# Class buat nampung method
class Evaluasi:
    def cek_array(self, data_array):
        for x in data_array: # Perulangan
            if x >= 75:      # Pengkondisian
                print(f"Nilai {x} : Lulus")
            else:
                print(f"Nilai {x} : Remidi")

# --- Eksekusi Program ---

sapa()

nilai = [60, 80]


hasil = tambah_poin(nilai[0])
print(f"Nilai setelah poin tambahan: {hasil}")


objek = Evaluasi()
objek.cek_array(nilai)