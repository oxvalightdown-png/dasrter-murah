import tkinter as tk                      # mengimpor library Tkinter agar bisa membuat GUI (tampilan aplikasi)

root = tk.Tk()                            # membuat window utama aplikasi
root.title("Calculator Select")           # memberi judul pada window aplikasi
root.geometry("700x600")                  # menentukan ukuran awal window (lebar x tinggi)

entry = tk.Entry(                         # membuat widget Entry sebagai layar kalkulator
    root,                                 # entry ditempatkan di window utama
    font=("Arial",50),                    # mengatur ukuran dan jenis font agar angka besar
    justify="right",                      # membuat teks rata kanan seperti kalkulator asli
    bg="lightgreen"                       # memberi warna hijau muda pada layar kalkulator
)
entry.grid(row=0, column=0, columnspan=4, sticky="nsew")   # menempatkan entry di baris 0 kolom 0 dan melebar sampai 4 kolom

def click(button):                        # fungsi untuk menampilkan angka/operator saat tombol ditekan
    current = entry.get()                 # mengambil teks yang sedang ada di entry
    entry.delete(0, tk.END)               # menghapus isi entry sementara
    entry.insert(0, current + button)     # memasukkan kembali isi lama + tombol yang ditekan

def equal():                              # fungsi untuk menghitung hasil operasi matematika
    result = eval(entry.get())            # menghitung ekspresi matematika yang ada di entry
    entry.delete(0, tk.END)               # menghapus isi entry setelah dihitung
    entry.insert(0, result)               # menampilkan hasil perhitungan ke entry

def clear():                              # fungsi untuk menghapus semua isi layar kalkulator
    entry.delete(0, tk.END)               # menghapus seluruh teks pada entry

buttons = [                               # daftar tombol yang akan dibuat (teks, baris, kolom)
("7",1,0), ("8",1,1), ("9",1,2), ("+",1,3),
("4",2,0), ("5",2,1), ("6",2,2), ("-",2,3),
("1",3,0), ("2",3,1), ("3",3,2), ("*",3,3),
("C",4,0), ("0",4,1), ("=",4,2), ("/",4,3)
]

for (text,row,col) in buttons:            # perulangan untuk membuat semua tombol secara otomatis

    if text == "=":                       # jika tombol adalah sama dengan
        btn = tk.Button(                  
            root,                         # tombol ditempatkan di window utama
            text=text,                    # teks tombol
            font=("Arial",30),            # ukuran font tombol
            height=2,                     # tinggi tombol
            bg="yellow",                  # warna tombol kuning
            activebackground="gold",      # warna saat tombol ditekan
            command=equal                 # menjalankan fungsi equal saat ditekan
        )

    elif text == "C":                     # jika tombol adalah clear
        btn = tk.Button(
            root,
            text=text,
            font=("Arial",30),
            height=2,
            bg="red",                     # memberi warna merah pada tombol clear
            fg="white",                   # warna teks putih agar terlihat jelas
            activebackground="darkred",   # warna saat tombol ditekan
            command=clear                 # menjalankan fungsi clear
        )

    else:                                 # tombol angka dan operator biasa
        btn = tk.Button(
            root,
            text=text,
            font=("Arial",30),
            height=2,
            command=lambda t=text: click(t)   # menjalankan fungsi click dan mengirim nilai tombol
        )

    btn.grid(row=row,column=col,sticky="nsew",padx=5,pady=5)  # menempatkan tombol pada posisi grid dengan jarak antar tombol

for i in range(5):                        # perulangan untuk mengatur 5 baris agar bisa membesar
    root.rowconfigure(i, weight=1)        # membuat baris mengikuti ukuran window

for i in range(4):                        # perulangan untuk mengatur 4 kolom
    root.columnconfigure(i, weight=1)     # membuat kolom ikut membesar saat window diperbesar

root.mainloop()                           # menjalankan aplikasi dan menjaga window tetap terbuka