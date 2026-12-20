class Kendaraan:
    def __init__(self, nama):
        self.nama = nama
        print(f"Sebuah Kendaraan '{self.nama}' dibuat.")

    def maju(self):
        print(f"{self.nama} bergerak maju.")

class Mobil(Kendaraan):
    def putar_AC(self):
        print(f"{self.nama}: AC dinyalakan, sejuk!")

print("--- Membuat Object Mobil ---")
avanza = Mobil("Avanza Putih")
avanza.maju()
avanza.putar_AC()

print("\n--- Membuat Object Kendaraan (Motor) ---")
motor = Kendaraan("Vario Hitam")
motor.maju()

motor = Kendaraan("Vario Hitam")
try:
    motor.putar_AC()
except AttributeError:
    print("Error: Kendaraan biasa tidak punya AC!")