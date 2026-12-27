class Kendaraan:
    # a. Class attribute
    bahan_bakar = "Bensin"

    # b. Constructor untuk inisialisasi merk, warna, dan tahun
    def __init__(self, merk, warna, tahun):
        self.merk = merk
        self.warna = warna
        self.tahun = tahun

    def info_kendaraan(self):
        return f"{self.merk} warna {self.warna} tahun {self.tahun}"


# Instansiasi 2 objek kendaraan
k1 = Kendaraan("Toyota Avanza", "Hitam", 2022)
k2 = Kendaraan("Honda Vario", "Merah", 2024)

# c. Demonstrasi perbedaan akses instance attribute dan class attribute
print("=== Akses Instance Attribute (berbeda tiap objek) ===")
print(f"k1 -> Merk: {k1.merk}, Warna: {k1.warna}, Tahun: {k1.tahun}")
print(f"k2 -> Merk: {k2.merk}, Warna: {k2.warna}, Tahun: {k2.tahun}")

print("\n=== Akses Class Attribute (berlaku umum untuk class & objek) ===")
print("Dari class Kendaraan :", Kendaraan.bahan_bakar)
print("Dari objek k1        :", k1.bahan_bakar)
print("Dari objek k2        :", k2.bahan_bakar)

# Mengubah instance attribute pada k1 saja (tidak mengubah k2)
k1.warna = "Silver"
print("\nSetelah warna k1 diubah menjadi Silver:")
print("Warna k1:", k1.warna)
print("Warna k2:", k2.warna)

# Mengubah class attribute melalui class (memengaruhi objek yang belum meng-override)
Kendaraan.bahan_bakar = "Pertamax"
print("\nSetelah bahan_bakar diubah lewat Kendaraan:")
print("Kendaraan.bahan_bakar:", Kendaraan.bahan_bakar)
print("k1.bahan_bakar       :", k1.bahan_bakar)
print("k2.bahan_bakar       :", k2.bahan_bakar)