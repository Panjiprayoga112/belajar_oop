class Hewan:
    def __init__(self, nama):
        self.nama = nama

    def suara(self):
        print(f"{self.nama} bersuara")

class kucing(Hewan):
   def suara(self):
        print(f"{self.nama} meow meow")

class anjing(Hewan):
   def suara(self):
       print(f"{self.nama} guk guk")

class sapi(Hewan):
    def suara(self):
        print(f"{self.nama} moww moww")

hewan_list = [
    kucing("kucing"),
    anjing("anjing"),
    sapi("sapi")
]

for hewan in hewan_list:
    hewan.suara()

