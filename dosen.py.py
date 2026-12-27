# a. Buat class Dosen dengan atribut nama dan nidn
class Dosen:
    def __init__(self, nama, nidn):
        self.nama = nama
        self.nidn = nidn

    # b. Tambahkan method ajar_mata_kuliah() yang menerima parameter mata_kuliah
    
    def ajar_mata_kuliah(self, mata_kuliah):
        return f"Dosen {self.nama} (NIDN: {self.nidn}) mengajar mata kuliah {mata_kuliah}"


# c. Instansiasi 2 object dosen dan panggil methodnya
dosen1 = Dosen("Dr. Andi Wijaya", "0123456789")
dosen2 = Dosen("Ir. Ratna Sari, M.Kom.", "0987654321")

print(dosen1.ajar_mata_kuliah("Pemrograman Berorientasi Objek"))
print(dosen2.ajar_mata_kuliah("Struktur Data"))