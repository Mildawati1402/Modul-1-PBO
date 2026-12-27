class ManajerInventori:
    def __init__(self, nama_toko):
        self.nama_toko = nama_toko
        # Menyimpan data barang dalam bentuk dictionary: {nama_barang: stok}
        self.inventori = {}

    # a & b. tambah_barang: menambah barang baru atau menambah stok barang yang sudah ada
    def tambah_barang(self, nama_barang, jumlah):
        if jumlah <= 0:
            return "Jumlah barang harus lebih dari 0"

        if nama_barang in self.inventori:
            self.inventori[nama_barang] += jumlah
            return f"Stok '{nama_barang}' ditambah {jumlah}. Total stok: {self.inventori[nama_barang]}"
        else:
            self.inventori[nama_barang] = jumlah
            return f"Barang '{nama_barang}' ditambahkan dengan stok {jumlah}"

    # a & b. hapus_barang: mengurangi stok barang atau menghapus barang dari inventori
    def hapus_barang(self, nama_barang, jumlah=None):
        if nama_barang not in self.inventori:
            return f"Barang '{nama_barang}' tidak ditemukan di inventori"

        # Jika jumlah tidak diisi, hapus seluruh item barang tersebut
        if jumlah is None:
            del self.inventori[nama_barang]
            return f"Barang '{nama_barang}' berhasil dihapus dari inventori"

        if jumlah <= 0:
            return "Jumlah pengurangan harus lebih dari 0"

        if jumlah > self.inventori[nama_barang]:
            return f"Stok '{nama_barang}' tidak mencukupi (tersedia: {self.inventori[nama_barang]})"

        self.inventori[nama_barang] -= jumlah
        if self.inventori[nama_barang] == 0:
            del self.inventori[nama_barang]
            return f"Stok '{nama_barang}' habis dan item dihapus dari inventori"

        return f"Stok '{nama_barang}' dikurangi {jumlah}. Sisa stok: {self.inventori[nama_barang]}"

    # a. lihat_inventori: menampilkan seluruh daftar barang dan stoknya
    def lihat_inventori(self):
        if not self.inventori:
            return f"Inventori {self.nama_toko} kosong."

        hasil = [f"=== Daftar Inventori {self.nama_toko} ==="]
        for barang, stok in self.inventori.items():
            hasil.append(f"- {barang}: {stok} unit")
        return "\n".join(hasil)


# c. Demonstrasi semua method yang telah dibuat
toko = ManajerInventori("Toko Jaya")

print(toko.tambah_barang("Buku Tulis", 20))
print(toko.tambah_barang("Pulpen", 15))
print(toko.tambah_barang("Buku Tulis", 10))
print(toko.hapus_barang("Pulpen", 5))
print(toko.hapus_barang("Buku Tulis", 50))
print(toko.lihat_inventori())