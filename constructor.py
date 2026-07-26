class Mahasiswa:
    nama = ""
    nim = ""

    def __init__(self, nama, nim):
        self.nama = nama
        self.nim = nim

    def __str__(self):
        return f"nama saya {self.nama} nim saya {self.nim}"
        
    def __eq__(self, other):
        return self.nim == other.nim
    
mhs = Mahasiswa("budi", 123456)

print(mhs.nama)
print(mhs.nim)

print (f"mahasiswa : {mhs}")

mhs2 = Mahasiswa("budi", 123356)
print (mhs == mhs2)

class BankAccount:
    no = ""
    saldo = 0

    def __init__(self, no, saldo=0):
        if saldo <0:
            raise valueError("saldo tidak boleh negatif")
        
        self.no = no
        self.saldo = saldo

eko = BankAccount("123456", 1000000)
# budi = BankAccount("123457", -2000000) #valueError
    