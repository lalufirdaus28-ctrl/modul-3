class TransportasiOnline:                  # SUPERCLASS (class induk)

    def __init__(self, nama, jarak):       # constructor: dijalankan saat objek dibuat
        self.nama = nama                   # simpan nama layanan
        self.jarak = jarak                 # simpan jarak (km)

    def hitung_biaya(self):                # rumus biaya induk
        return self.jarak * 2000           # jarak x 2000

    def tampilkan_info(self):              # cetak info (TIDAK di-override)
        print("Nama layanan:", self.nama)                # cetak nama
        print("Jarak perjalanan:", self.jarak, "km")     # cetak jarak
        print("Biaya perjalanan:", self.hitung_biaya())  # cetak biaya sesuai subclass


class Bike(TransportasiOnline):            # SUBCLASS 1 (anak dari TransportasiOnline)

    def __init__(self, jarak):             # OVERRIDE __init__
        super().__init__("Bike", jarak)    # panggil constructor induk, nama = "Bike"

    def hitung_biaya(self):                # OVERRIDE hitung_biaya
        return (self.jarak * 7000)         # km saja


class Car(TransportasiOnline):             # SUBCLASS 2 (anak dari TransportasiOnline)

    def __init__(self, jarak):             # OVERRIDE __init__
        super().__init__("Car", jarak)     # panggil constructor induk, nama = "Car"

    def hitung_biaya(self):                # OVERRIDE hitung_biaya
        return (self.jarak * 7000) + 5000  # km + biaya tetap


class Premium(TransportasiOnline):         # SUBCLASS 3 (anak dari TransportasiOnline)

    def __init__(self, jarak):             # OVERRIDE __init__
        super().__init__("Premium", jarak) # panggil constructor induk, nama = "Premium"

    def hitung_biaya(self):                # OVERRIDE hitung_biaya
        return (self.jarak * 7000) + 5000 + 10000  # km + biaya tetap + premium


# Pengujian dengan print
bike = Bike(5)                             # buat objek Bike, 5 km
car = Car(5)                               # buat objek Car, 5 km
premium = Premium(5)                       # buat objek Premium, 5 km

print("=== Bike ===")                      # judul
print("Biaya:", bike.hitung_biaya())       # 5 x 7000 = 35000

print("=== Car ===")                       # judul
print("Biaya:", car.hitung_biaya())        # 35000 + 5000 = 40000

print("=== Premium ===")                   # judul
print("Biaya:", premium.hitung_biaya())    # 35000 + 5000 + 10000 = 50000

print()                                    # baris kosong
print("=== Pakai tampilkan_info() ===")    # judul
bike.tampilkan_info()                      # info Bike
print()                                    # baris kosong
car.tampilkan_info()                       # info Car
print()                                    # baris kosong
premium.tampilkan_info()                   # info Premium