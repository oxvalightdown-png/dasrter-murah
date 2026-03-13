import tkinter as tk                      # mengimpor library Tkinter untuk membuat GUI         

root = tk.Tk()                            # membuat window utama aplikasi                   #root adalah variable yg berarti akar          #Tk() adalah fungsi / class yang membuat jendela utama aplikasi.
root.title("crayz calculator")            # memberi judul window
root.geometry("700x600")                  # ukuran window                                   #geometry() adalah method (fungsi bawaan) dari window Tkinter yang digunakan untuk menentukan ukuran window

entry = tk.Entry(                         # membuat layar kalkulator                        #entry adalah variable yg berarti masukan      #Entry adalah widget untuk input teks satu baris
    root,                                 # menentukan letak Entry pada root 
    font=("Arial",55),                    # ukuran font besar
    justify="right",                      # teks rata kanan
    bg="#73F687"                        # warna hijau muda
    
)

entry.grid(                               # menempatkan entry di grid .grid adalah method yang digunakan utk  menempatkan wignet pada layout berbentuk tabel
    row=0,
    column=0,
    columnspan=4,                         # memuat 4 kolom
    sticky="nsew",
    padx=5,
    pady=5
)


def click(button):                        # fungsi saat tombol ditekan
    current = entry.get()                 # mengambil isi entry
    entry.delete(0, tk.END)               # menghapus isi sementara
    entry.insert(0, current + button)     # menambahkan tombol ke layar


def equal():                              # fungsi menghitung
    try:
        result = eval(entry.get())        # menghitung operasi matematika

        normal = str(result)              # ubah ke string
        reversed_result = normal[::-1]    # membalik hasil (kalkulator aneh)

        entry.delete(0, tk.END)
        entry.insert(0, reversed_result)

    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")


def clear():                              # fungsi menghapus layar
    entry.delete(0, tk.END)


buttons = [                               # daftar tombol
("7",1,0), ("8",1,1), ("9",1,2), ("/",1,3),
("4",2,0), ("5",2,1), ("6",2,2), ("*",2,3),
("1",3,0), ("2",3,1), ("3",3,2), ("-",3,3),
("0",4,0), (".",4,1), ("+",4,2), ("=",4,3),
("C",5,0)
]


for (text,row,col) in buttons:            # membuat tombol satu per satu

    if text == "=":                       # tombol sama dengan
        btn = tk.Button(
            root,
            text=text,
            font=("Arial",28),
            height=2,
            bg="orange",
            activebackground="darkorange",
            command=equal
        )

    elif text == "C":                     # tombol clear
        btn = tk.Button(
            root,
            text=text,
            font=("Arial",28),
            height=2,
            bg="red",
            fg="white",
            activebackground="darkred",
            command=clear
        )

        btn.grid(                         # tombol C melebar 4 kolom
            row=row,
            column=0,
            columnspan=4,
            sticky="nsew",
            padx=5,
            pady=5
        )
        continue

    elif text in ["+","-","*","/"]:       # tombol operator
        btn = tk.Button(
            root,
            text=text,
            font=("Arial",28),
            height=2,
            bg="#7fbfff",
            activebackground="#4da6ff",
            command=lambda t=text: click(t)
        )

    else:                                 # tombol angka
        btn = tk.Button(
            root,
            text=text,
            font=("Arial",28),
            height=2,
            bg="#f0f0f0",
            activebackground="#d0d0d0",
            command=lambda t=text: click(t)
        )

    btn.grid(                             # menempatkan tombol
        row=row,
        column=col,
        sticky="nsew",
        padx=5,
        pady=5
    )


for i in range(6):                        # membuat baris fleksibel
    root.rowconfigure(i, weight=1)

for i in range(4):                        # membuat kolom fleksibel
    root.columnconfigure(i, weight=1)


root.mainloop()                           # menjalankan aplikasi