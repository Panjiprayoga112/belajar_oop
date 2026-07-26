class Kendaraan:
    def __init__(self, merek, tahun):
        self.merek = merek
        self.tahun = tahun

    def info(self):
        return f"merek: {self.merek}, tahun: {self.tahun}"
    
    def nyalakan(self):
        print(f"merek {self.merek} dinyalakan")

class mobil(Kendaraan):

    def __init__ (self, merek, tahun, jumlah_roda):
        super().__init__(merek, tahun)
        self.jumlah_roda = jumlah_roda

    def mobil(self):
        print(f"merek {self.merek} mobil dinyalakan")

    def klakson(self):
        print(f"merek {self.merek} mobil membunyikan klakson")

class Motor(Kendaraan):

    def nyalakan(self):
        print(f"{self.merek} otomatis di nyalakan")
    def motor(self):
        print(f"{self.merek} motor dinyalakan")

    def klakson(self):
        print(f"merek {self.merek} motor membunyikan klakson")

avanza = mobil("avanza",2020, 4)
avanza.nyalakan()
avanza.klakson()
print(avanza.jumlah_roda)

scoopy = Motor("scoopy",2021)
scoopy.nyalakan()
scoopy.klakson()

terioz = mobil("terioz", 2020, 4)
terioz.nyalakan()






