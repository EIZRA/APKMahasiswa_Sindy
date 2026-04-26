import tkinter as tk
from tkinter import messagebox

# Jendela Utama
root = tk.Tk()
root.title("Aplikasi Data Mahasiswa - Pink Edition")
root.geometry("500x850") # Window luar
root.configure(bg="#fce4ec")

# --- FUNGSI LOGIKA ---

def proses_data():
    nama = entry_nama.get()
    npm = entry_npm.get()
    jurusan = entry_jurusan.get()
    kode_mk = entry_kode_mk.get()
    nama_mk = entry_nama_mk.get()
    
    if not all([nama, npm, jurusan, kode_mk, nama_mk]):
        messagebox.showwarning("Peringatan", "Semua kolom harus diisi!")
        return
        
    try:
        nilai = float(entry_nilai.get() or 0)
        if nilai >= 80: grade = "A"
        elif nilai >= 70: grade = "B"
        elif nilai >= 60: grade = "C"
        elif nilai >= 50: grade = "D"
        else: grade = "E"
        
        tambah_kotak_riwayat(npm, nama, jurusan, nama_mk, kode_mk, nilai, grade)
        
        for e in [entry_nama, entry_npm, entry_jurusan, entry_kode_mk, entry_nama_mk, entry_nilai]:
            e.delete(0, tk.END)
            
    except ValueError:
        messagebox.showerror("Error", "Nilai harus berupa angka!")

def tambah_kotak_riwayat(npm, nama, jurusan, mk, kode, nilai, grade):
    frame_kartu = tk.Frame(scrollable_frame, bg="#fdf2f8", highlightbackground="#f48fb1", highlightthickness=1)
    frame_kartu.pack(fill="x", pady=5, padx=5)
    
    btn_hapus = tk.Button(frame_kartu, text="✕", font=("Arial", 8, "bold"),
                          bg="#fdf2f8", fg="black", bd=0, cursor="hand2",
                          activebackground="#f48fb1",
                          command=frame_kartu.destroy) 
    btn_hapus.pack(side="right", anchor="ne", padx=8, pady=8)

    info_text = (
        f"NPM     : {npm}\n"
        f"Nama    : {nama}\n"
        f"Jurusan : {jurusan}\n"
        f"MK      : {mk} ({kode})\n"
        f"Nilai   : {nilai} | Grade : {grade}"
    )
    
    lbl_info = tk.Label(frame_kartu, text=info_text, font=("Courier New", 9, "bold"), 
                        bg="#fdf2f8", fg="black", justify="left", anchor="w")
    lbl_info.pack(side="left", padx=10, pady=10, expand=True, fill="x")

# --- TAMPILAN IPHONE STYLE (LEBAR & BERJARAK) ---

# width=380 agar lebar, height=750 agar tidak terlalu panjang/full kebawah
iphone_bezel = tk.Frame(root, bg="#f8bbd0", bd=0, highlightbackground="#f06292", highlightthickness=4)
iphone_bezel.place(relx=0.5, rely=0.5, anchor="center", width=380, height=750)

# Notch
notch = tk.Frame(iphone_bezel, bg="#f06292", width=130, height=25)
notch.pack(pady=(12, 0))

# Layar
screen = tk.Frame(iphone_bezel, bg="#ffffff")
screen.pack(expand=True, fill="both", padx=12, pady=15)

tk.Label(screen, text="DATA MAHASISWA", font=("Helvetica", 14, "bold"), bg="white", fg="#ad1457").pack(pady=(10, 10))

def buat_input(parent, label_text):
    container = tk.Frame(parent, bg="white")
    container.pack(fill="x", padx=30, pady=2)
    tk.Label(container, text=label_text, font=("Helvetica", 8, "bold"), bg="white", fg="#f06292").pack(anchor="w")
    entry = tk.Entry(container, font=("Helvetica", 10), bg="#fdf2f8", fg="black", relief="flat")
    entry.pack(fill="x", ipady=4)
    return entry

entry_npm = buat_input(screen, "NPM")
entry_nama = buat_input(screen, "NAMA MAHASISWA")
entry_jurusan = buat_input(screen, "JURUSAN")
entry_kode_mk = buat_input(screen, "KODE MATA KULIAH")
entry_nama_mk = buat_input(screen, "NAMA MATA KULIAH")
entry_nilai = buat_input(screen, "NILAI MK")

btn_simpan = tk.Button(screen, text="SIMPAN DATA", command=proses_data, 
                       bg="#f06292", fg="white", font=("Helvetica", 10, "bold"), relief="flat", cursor="hand2")
btn_simpan.pack(pady=15, padx=60, fill="x", ipady=6)

tk.Label(screen, text="RIWAYAT DATA", font=("Helvetica", 8, "bold"), bg="white", fg="#f48fb1").pack()

# Container Riwayat
container_riwayat = tk.Frame(screen, bg="white")
container_riwayat.pack(fill="both", expand=True, padx=12, pady=5)

canvas = tk.Canvas(container_riwayat, bg="white", highlightthickness=0)
scrollbar = tk.Scrollbar(container_riwayat, orient="vertical", command=canvas.yview)
scrollable_frame = tk.Frame(canvas, bg="white")

scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
# Lebar konten riwayat disesuaikan
canvas.create_window((0, 0), window=scrollable_frame, anchor="nw", width=320)
canvas.configure(yscrollcommand=scrollbar.set)

canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

# Home Bar
tk.Frame(screen, bg="#f8bbd0", width=100, height=5).pack(pady=10)

root.mainloop()