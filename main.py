import math
import tkinter as tk
from tkinter import ttk, messagebox

# ==========================================
# MODUL 4: FUNCTION 
# ==========================================
format_rp = lambda n: f"Rp {int(n):,}".replace(",", ".")

def hitung_denda(harga_sewa, jam_telat):
    """Modul 2 & 4: Pengkondisian denda bertingkat"""
    if jam_telat <= 1:
        return 0, "Bebas Denda (<= 1 jam)"
    elif jam_telat <= 4:
        jam = math.ceil(jam_telat)
        persen = jam * 10
        return harga_sewa * (persen / 100), f"Denda {persen}% ({jam} jam)"
    else:
        return harga_sewa * 2, "Denda 2x Lipat (> 4 jam)"


# ==========================================
# MODUL 5 & 6: OOP (Inheritance, Encapsulation, Polymorphism)
# ==========================================
class Kamera:
    def __init__(self, nama, harga):
        self.__nama = nama        # Private attribute (Encapsulation)
        self.__harga = harga

    def get_nama(self):           # Getter
        return self.__nama

    def get_harga(self):
        return self.__harga

    def biaya_cek(self):          #  Method untuk di-override (Polymorphism)
        return 0

class Mirrorless(Kamera):         # Inheritance
    def biaya_cek(self):
        return 5000               # Biaya pembersihan sensor

class DSLR(Kamera):               # Inheritance
    def biaya_cek(self):
        return 10000              # Biaya cek shutter


# ==========================================
# MODUL 7: QUEUE (FIFO) & STACK (LIFO)
# ==========================================
class AntreanQueue:
    def __init__(self):
        self.data = []            # List / Array (Modul 1)

    def enqueue(self, item):
        self.data.append(item)

    def dequeue(self):
        return self.data.pop(0) if self.data else None

class RiwayatStack:
    def __init__(self):
        self.data = []

    def push(self, item):
        self.data.append(item)

    def pop(self):
        return self.data.pop() if self.data else None


# ==========================================
# MODUL 8: GUI TKINTER
# ==========================================
class AppDendaKamera:
    def __init__(self, root):
        self.root = root
        self.root.title("Denda Sewa Kamera")
        self.root.geometry("620x420")

        # Modul 1: List objek kamera
        self.katalog = [
            Mirrorless("Sony A6400", 150000),
            Mirrorless("Fujifilm X-T30", 180000),
            DSLR("Canon EOS 6D", 200000),
            DSLR("Nikon D750", 190000)
        ]
        self.queue = AntreanQueue()
        self.stack = RiwayatStack()

        self.buat_gui()

    def buat_gui(self):
        # Frame Kiri (Input)
        kiri = tk.LabelFrame(self.root, text=" Input Pengembalian ", padx=10, pady=10)
        kiri.pack(side="left", fill="both", expand=True, padx=10, pady=10)

        tk.Label(kiri, text="Nama Penyewa:").pack(anchor="w")
        self.ent_nama = tk.Entry(kiri)
        self.ent_nama.pack(fill="x", pady=3)

        tk.Label(kiri, text="Pilih Kamera:").pack(anchor="w")
        # Modul 3: Perulangan FOR untuk mengisi Combobox
        self.cb_kamera = ttk.Combobox(
            kiri, state="readonly",
            values=[f"{k.get_nama()} - {format_rp(k.get_harga())}" for k in self.katalog]
        )
        self.cb_kamera.current(0)
        self.cb_kamera.pack(fill="x", pady=3)

        tk.Label(kiri, text="Terlambat (Jam):").pack(anchor="w")
        self.ent_telat = tk.Entry(kiri)
        self.ent_telat.insert(0, "0")
        self.ent_telat.pack(fill="x", pady=3)

        tk.Label(kiri, text="Kondisi Body kamera:").pack(anchor="w")
        self.cb_kondisi = ttk.Combobox(
            kiri, state="readonly",
            values=["1 - Normal (Rp 0)", "2 - Kotor (+Rp 25.000)", "3 - Lecet (+Rp 75.000)"]
        )
        self.cb_kondisi.current(0)
        self.cb_kondisi.pack(fill="x", pady=3)

        tk.Button(
            kiri, text="Tambah Antrean (Enqueue)", bg="#0F4ED8", fg="white",
            command=self.tambah_antrean
        ).pack(fill="x", pady=12)

        # Frame Kanan (Queue & Stack)
        kanan = tk.Frame(self.root)
        kanan.pack(side="right", fill="both", expand=True, padx=10, pady=10)

        # Queue
        f_q = tk.LabelFrame(kanan, text=" Antrean Cek (Queue - FIFO) ", padx=8, pady=5)
        f_q.pack(fill="both", expand=True)
        self.lb_queue = tk.Listbox(f_q, height=6)
        self.lb_queue.pack(fill="both", expand=True)
        tk.Button(
            f_q, text="Proses & Cetak Denda (Dequeue)", bg="#16a34a", fg="white",
            command=self.proses_antrean
        ).pack(fill="x", pady=4)

        # Stack
        f_s = tk.LabelFrame(kanan, text=" Riwayat Selesai (Stack - LIFO) ", padx=8, pady=5)
        f_s.pack(fill="both", expand=True, pady=(8, 0))
        self.lb_stack = tk.Listbox(f_s, height=6)
        self.lb_stack.pack(fill="both", expand=True)
        tk.Button(
            f_s, text="Batalkan Terakhir (Pop)", bg="#dc2626", fg="white",
            command=self.batalkan_terakhir
        ).pack(fill="x", pady=4)

    def update_list(self):
        self.lb_queue.delete(0, tk.END)
        for item in self.queue.data:
            self.lb_queue.insert(tk.END, f"{item['nama']} | {item['kamera']} | Telat {item['telat']}j")

        self.lb_stack.delete(0, tk.END)
        for item in reversed(self.stack.data):
            self.lb_stack.insert(tk.END, f"{item['nama']} - Total Denda: {format_rp(item['total'])}")

    def tambah_antrean(self):
        nama = self.ent_nama.get().strip()
        try:
            telat = float(self.ent_telat.get())
            if not nama or telat < 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Nama wajib diisi dan jam telat tidak boleh negatif!")
            return

        cam = self.katalog[self.cb_kamera.current()]
        denda_telat, ket = hitung_denda(cam.get_harga(), telat)

        # Modul 2: Match-Case kondisi fisik
        match self.cb_kondisi.get()[0]:
            case "2":
                denda_fisik = 25000
            case "3":
                denda_fisik = 75000
            case _:
                denda_fisik = 0

        total = denda_telat + denda_fisik + cam.biaya_cek()

        self.queue.enqueue({
            "nama": nama,
            "kamera": cam.get_nama(),
            "telat": telat,
            "ket": ket,
            "denda_telat": denda_telat,
            "denda_fisik": denda_fisik,
            "biaya_cek": cam.biaya_cek(),
            "total": total
        })
        self.ent_nama.delete(0, tk.END)
        self.update_list()

    def proses_antrean(self):
        data = self.queue.dequeue()
        if not data:
            messagebox.showwarning("Kosong", "Antrean kosong!")
            return

        self.stack.push(data)
        self.update_list()
        messagebox.showinfo(
            "Nota Denda",
            f"Penyewa: {data['nama']}\n"
            f"Kamera : {data['kamera']}\n"
            f"Status : {data['ket']}\n"
            f"Denda Telat : {format_rp(data['denda_telat'])}\n"
            f"Denda Fisik : {format_rp(data['denda_fisik'])}\n"
            f"Biaya Cek   : {format_rp(data['biaya_cek'])}\n"
            f"Total Bayar : {format_rp(data['total'])}"
        )

    def batalkan_terakhir(self):
        if self.stack.pop():
            self.update_list()
        else:
            messagebox.showwarning("Kosong", "Riwayat masih kosong!")


if __name__ == "__main__":
    root = tk.Tk()
    AppDendaKamera(root)
    root.mainloop()
