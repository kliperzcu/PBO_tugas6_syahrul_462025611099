# Parent Class
class Kendaraan:
    def __init__(self, nama):
        self.nama = nama
        print(f"Kendaraan {self.nama} dibuat")

    def info(self):
        print(f"Ini adalah kendaraan bernama {self.nama}")


# Child Class 1
class Mobil(Kendaraan):
    def __init__(self, nama):
        super().__init__(nama)
        print("Class Mobil aktif")

    def berjalan(self):
        print(f"{self.nama} berjalan di darat")


# Child Class 2
class Perahu(Kendaraan):
    def __init__(self, nama):
        super().__init__(nama)
        print("Class Perahu aktif")

    def berlayar(self):
        print(f"{self.nama} berlayar di air")


# Multiple Inheritance + Diamond Problem
class Amphibi(Mobil, Perahu):
    def __init__(self, nama):
        super().__init__(nama)
        print("Class Amphibi aktif")

    def mode(self):
        print(f"{self.nama} bisa berjalan dan berlayar")


# Membuat objek
kendaraan1 = Amphibi("AmphiCar")

print("\n=== OUTPUT METHOD ===")
kendaraan1.info()
kendaraan1.berjalan()
kendaraan1.berlayar()
kendaraan1.mode()

print("\n=== MRO (Method Resolution Order) ===")
print(Amphibi.__mro__)