class karyawan :
    def __init__(self, nama, jabatan, gaji:int):
        self.nama = nama
        self.jabatan = jabatan
        self.gaji = gaji

    def tampilkan_info(self) :
        return f"Nama : {self.nama}\nJabatan = {self.jabatan}\nGaji = {self.gaji}"
       

    def naikkanGaji(self, tambah:int) :
        self.gaji += tambah
       
try :
    nama = str(input("Isikan Nama : "))
    jabatan = str(input("Isi jabatan : "))
    gaji = int(input("Isikan Gaji : "))

    karyawan1 = karyawan(nama = nama, jabatan = jabatan, gaji = gaji )

    print(karyawan1.tampilkan_info())
    print("GAJI AWAL")
    print(karyawan1.gaji)
    print("GAJI SETELAH DITAMBAH")
    karyawan1.naikkanGaji(200000)
    print(karyawan1.gaji)
except ValueError :
    print ("Nilai gaji harus berupa angka")