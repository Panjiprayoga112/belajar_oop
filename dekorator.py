class Matematika:

    @staticmethod
    def tambah(a, b):
        return a + b
    
print(Matematika.tambah(3, 9))

class BankAccount:
    no = ""
    balance = 0
    activated = True

    def __init__(self, no, balance=0):
        self.no = no
        self.balance = balance

    @classmethod
    def disabled(cls, no, balance=0):
        result = cls(no, balance)
        result.activated = False
        return result
    

bank_account1 = BankAccount("123456", 1000)
print(f"{bank_account1.no}, {bank_account1.balance}, {bank_account1.activated}")

bank_account2 = BankAccount.disabled("789012", 500)
print(f"{bank_account2.no}, {bank_account2.balance}, {bank_account2.activated}")


class Category:

    nama = ""

    @property
    def name(self):
        return self._nama
    
    @name.setter
    def name(self, nama):
        if nama == "":
            raise ValueError("Nama tidak boleh kosong")
        self._nama = nama

category1 = Category()
category1.name = "Panji"
print(category1.name)


