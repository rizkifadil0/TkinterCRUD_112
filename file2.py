import tkinter as tk
# untuk mebgaktifkan tkinter yang digunakan untuk GUI
import sqlite3
# Mengimpor sqlite3 agar dapat menggunakan fungsi sql dalam python
import tkinter.messagebox as msg #msg digunakan untuk menampilkan pesan msg
from tkinter import ttk


# fungsi untuk mengkoneksikan database ke sebuah variable 
def koneksi():
    return sqlite3.connect("Input_Nilai.db")
    # membuat agar fungsi ini terkoneksi ke dalam database 'Input_Nilai.db'

# membuat tabel Mahasiswa
# fungsi untuk 
def create_table():
    con = koneksi() # menghubungkan agar con menjadi variable yang dapat memakai fungsi sqlite
    cur = con.cursor()
    # cur.execute digunakan untuk melakukan perintah SQL
    cur.execute("""
        CREATE TABLE IF NOT EXISTS Mahasiswa (
            ID INTEGER PRIMARY KEY AUTOINCREMENT,
            Nama VARCHAR NOT NULL,
            Biology INTEGER NOT NULL,
            Fisika INTEGER NOT NULL,
            Inggris INTEGER NOT NULL,
            Prediksi_Fakultas VARCHAR
        );
    """)
    con.commit()
    # untuk meng-apply perubahan ke database seperti commit pada umumnya
    con.close()
    # untuk memutuskan program kedalam database program ke database 

# membuat perbandingan nilai untuk masuk fakultas 
def prediksi_fakultas(bio, fis, ing):
    highest = max(bio, fis, ing)
    # max() digunakan untuk mendapatkan nilai paling tinggi di antara ketiga pelajaran berikut,  
    #jadi untuk perbandingan siapa yang paling besar, lebih efisien menggunakan fungsi max()
    if highest == bio:
        return "Kedokteran"
    elif highest == fis:
        return "Teknik"
    else:
        return "Bahasa"

# membuat penambahan data
# fungsi untuk menambahkan data dengan parameter berikut (Nama: str, Biology: int, Fisika: int, Inggris: int)
def insert_data(Nama: str, Biology: int, Fisika: int, Inggris: int) -> int: # -> int agar nilai yang dikembalikan berupa integer

    prediksi = prediksi_fakultas(Biology, Fisika, Inggris)

    con = koneksi() # untyuk menghunbungkan ke database
    cur = con.cursor() # untuk membuat object untuk agar dapat di execute()
    cur.execute("""
        INSERT INTO Mahasiswa (Nama, Biology, Fisika, Inggris, Prediksi_Fakultas)
        VALUES (?, ?, ?, ?, ?)
    """, (Nama, Biology, Fisika, Inggris, prediksi))

    con.commit() # sama seperti commit pada umumnya
    rid = cur.lastrowid # Mengambil ID dari data terakhir yang dimasukkan
    con.close()
    return rid # Variabel rid menyimpan ID tersebut

# baca data
def readdata(): 
    con = koneksi()
    cur = con.cursor()
    cur.execute("SELECT * FROM Mahasiswa") # mengeksikusi Query yaitu 'select'
    rows = cur.fetchall() # karena jika hanya select 
    con.close() # menutup koneksi ke database
    return rows 

# GUI class
# untuk interface 
class mahasiswa(tk.Tk):
    def __init__(self):
        super().__init__() # menginisialisasi class
        self.title("Insert dan Read Data Mahasiswa") # membuat judul
        self.geometry("600x420") # menetukan ukuran interface dalam pixel 
        self.configure(bg="#f0f2f5") # menentukan background GUI

        create_table()  # memanggil fungsi membuat table  

        frm = tk.Frame(self, bg="#ffffff", padx=12, pady=12) # membuat frame sebagai alas dari UI
        frm.pack(padx=16, pady=12, fill="x") # pack untuk mengatur tataletak ukuran dari frame

        tk.Label(frm, text="Nama : ", bg="#ffffff").grid(row=0, column=0, sticky="w") # membuat label bertuliskan "Nama : "
        self.ent_name = tk.Entry(frm, width=30) # Membuat inputteks disamping label Nama : 
        self.ent_name.grid(row=0, column=1, sticky="w", padx=6, pady=6) #mengatur tataletak inputteks dengan grid

        tk.Label(frm, text="Nilai(0-100) : ", bg="#ffffff", font="14px").grid(row=1, column=0, sticky="w") # membuat label nilai 0-100

        tk.Label(frm, text="Biologi :", bg="#ffffff").grid(row=2, column=0, sticky="w") # membuat label Biologi dan inputteksnya
        self.ent_bio = tk.Entry(frm, width=5)
        self.ent_bio.grid(row=2, column=1, sticky="w", padx=6, pady=6)#mengatur tataletak inputteks dengan grid

        tk.Label(frm, text="Fisika :", bg="#ffffff").grid(row=3, column=0, sticky="w")# membuat label Fisika dan inputteksnya
        self.ent_fisi = tk.Entry(frm, width=5)
        self.ent_fisi.grid(row=3, column=1, sticky="w", padx=6, pady=6)#mengatur tataletak inputteks dengan grid

        tk.Label(frm, text="Inggris :", bg="#ffffff").grid(row=4, column=0, sticky="w")# membuat label Inggris dan inputteksnya
        self.ent_ingg = tk.Entry(frm, width=5)
        self.ent_ingg.grid(row=4, column=1, sticky="w", padx=6, pady=6)#mengatur tataletak inputteks dengan grid

        btn_frame = tk.Frame(frm, bg="#ffffff") # membuat button frame untuk tempat button
        btn_frame.grid(row=5, column=0, columnspan=2, pady=(6,0)) # mengatur tempat button itu dengan grid (didalam 'tempat button' 
                                                                    # bisa diatur dengan pack())

        # Tombol Tambah -> memanggil method class ini
        self.btn_add = tk.Button(btn_frame, text="Tambah", width=10, command=self.insert_data_gui)
        self.btn_add.pack(side="left", padx=6) # membuat button 'tambah' di dalam 'frame button'

        self.btn_clear = tk.Button(btn_frame, text="Clear", width=10, command=self.clear_inputs)
        self.btn_clear.pack(side="left", padx=6) # membuat button 'clear' untuk membersihkan 'input'


        cols = ("ID", "Nama", "Biology", "Fisika", "Inggris", "Prediksi_Fakultas") # untuk membuat table di GUI dan cols itu untuk kolom entitas dalam tabel 
                                                                                    # entitasnya ada "ID", "Nama", "Biology", "Fisika", "Inggris", "Prediksi_Fakultas"
        self.tree = ttk.Treeview(self, columns=cols, show="headings", height=12)
        self.tree.heading("ID", text="ID") # membuat agar entitas ID didisplay dengan teks "ID"
        self.tree.column("ID", width=50, anchor="center") # mengedit kolom ID agar lebarnya 50 px dan align teks dalam kolom itu center
        self.tree.heading("Nama", text="Nama") # membuat agar entitas Nama didisplay dengan teks "Nama"
        self.tree.column("Nama", width=150) # mengedit kolom Nama agar lebarnya 150 px dan align teks dalam kolom itu center
        self.tree.heading("Biology", text="Biologi") # membuat agar entitas Biology didisplay dengan teks "Biology"
        self.tree.column("Biology", width=80, anchor="center")  # mengedit kolom Biology agar lebarnya 80 px dan align teks dalam kolom itu center
        self.tree.heading("Fisika", text="Fisika") # membuat agar entitas Fisika didisplay dengan teks "Fisika"
        self.tree.column("Fisika", width=80, anchor="center") # mengedit kolom Fisika agar lebarnya 80 px dan align teks dalam kolom itu center
        self.tree.heading("Inggris", text="Inggris") # membuat agar entitas Inggris didisplay dengan teks "Inggris"
        self.tree.column("Inggris", width=80, anchor="center") # mengedit kolom Inggris agar lebarnya 80 px dan align teks dalam kolom itu center
        self.tree.heading("Prediksi_Fakultas", text="Prediksi Fakultas") # membuat agar entitas Prediksi_Fakultas didisplay dengan teks "Prediksi Fakultas"
        self.tree.column("Prediksi_Fakultas", width=150, anchor="center") # mengedit kolom Prediksi Fakultas agar lebarnya 150 px dan align teks dalam kolom itu center
        self.tree.pack(padx=16, pady=(0,12), fill="both", expand=True) # menempatkan widget Treeview ke dalam jendela menggunakan layout manager .pack().
        self.read_data() # memanggil perintah read data agar dapat ditampilkan di GUI

    # validasi input
    def validate(self):
        try:
            name = self.ent_name.get().strip()
            bio = int(self.ent_bio.get())
            fis = int(self.ent_fisi.get())
            ing = int(self.ent_ingg.get())

            if not name:
                raise ValueError("Nama tidak boleh kosong.")
            for n in (bio, fis, ing):
                if n < 0 or n > 100:
                    raise ValueError("Nilai harus 0–100.")

            return name, bio, fis, ing

        except ValueError as e:
            msg.showerror("Input Error", str(e))
            return None
         
        # Fungsi validate() diatas digunakan untuk memastikan bahwa semua data 
        # yang diinputkan pengguna benar dan layak diproses sebelum disimpan ke dalam database. 
        # dengan mengambil nilai dari setiap input (nama, nilai Biologi, Fisika, dan Inggris), 
        # lalu memeriksanya satu per satu. Pertama, fungsi memastikan bahwa nama tidak kosong dengan menghapus spasi dan memeriksanya. Kemudian, 
        # fungsi mencoba mengubah nilai-nilai mata pelajaran menjadi integer untuk memastikan bahwa pengguna benar-benar memasukkan angka. 
        # Setelah itu, fungsi melakukan validasi bahwa semua nilai berada dalam rentang yang benar, yaitu 0 sampai 100. 
        # Jika ada kesalahan — misalnya nama kosong, 
        # input bukan angka, atau nilai di luar rentang — fungsi akan memunculkan pesan kesalahan lewat popup dan mengembalikan None, 
        # sehingga proses penyimpanan data dibatalkan.

    # insert ke database
    def insert_data_gui(self): # fungsi ini untuk tombol add
        data = self.validate()
        if not data:
            return

        name, bio, fis, ing = data
        new_id = insert_data(name, bio, fis, ing)

        msg.showinfo("Sukses", f"Data berhasil disimpan (ID={new_id})") # pesan bahwa data berhasil ditambahkan

        self.read_data()
        self.clear_inputs()

    # fungsi clear
    def clear_inputs(self): #dinukan untu mengosongkan seluruh input teks 
        self.ent_name.delete(0, tk.END)
        self.ent_bio.delete(0, tk.END)
        self.ent_fisi.delete(0, tk.END)
        self.ent_ingg.delete(0, tk.END)

    # baca databasenya
    def read_data(self):
        for item in self.tree.get_children(): # mengambil seluruh baris (items) yang ada di dalam tabel Treeview
            self.tree.delete(item) # menghapus satu per satu item dari tabel.

        rows = readdata() #memanggil fungsi readdata() untuk membaca seluruh data dari database SQLite.
        for r in rows:
            self.tree.insert("", tk.END, values=r)

# program utama
if __name__ == "__main__":
    app = mahasiswa() 
    app.mainloop()
# memanggil program utama 