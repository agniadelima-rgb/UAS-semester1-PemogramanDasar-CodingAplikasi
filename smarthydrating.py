import tkinter as tk
from tkinter import messagebox

# =========================
# Fungsi hitung air minum
# =========================
def hitung_air():
    try:
        berat = float(entry_berat.get())
        kebutuhan = berat * 30  # ml per hari
        hasil_label.config(
            text=f"Kebutuhan air harian:\n{int(kebutuhan)} ml / hari"
        )
    except:
        messagebox.showerror("Error", "Masukkan berat badan dengan benar!")

# =========================
# Jendela utama
# =========================
root = tk.Tk()
root.title("Smart Hydrating App")
root.geometry("350x300")

# =========================
# Judul
# =========================
judul = tk.Label(root, text="💧 Smart Hydrating 💧", font=("Arial", 16))
judul.pack(pady=10)

# =========================
# Input berat badan
# =========================
label_berat = tk.Label(root, text="Masukkan Berat Badan (kg):")
label_berat.pack()

entry_berat = tk.Entry(root)
entry_berat.pack(pady=5)

# =========================
# Tombol hitung
# =========================
btn_hitung = tk.Button(root, text="Hitung Kebutuhan Air", command=hitung_air)
btn_hitung.pack(pady=10)

# =========================
# Hasil
# =========================
hasil_label = tk.Label(root, text="", font=("Arial", 12))
hasil_label.pack(pady=10)

# =========================
# Jalankan aplikasi
# =========================
root.mainloop()
