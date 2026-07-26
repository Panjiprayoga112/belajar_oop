class BankAccount:
    __no = ""
    __balance = 0

    def __init__(self, no):
        self.__no = no

    @property
    def balance(self):
        return self.__balance
    
    def topup(self, topup__amount):
        if topup__amount > 0:
            self.__balance += topup__amount
        # if topup__amount > 1000000:
        #     raise ValueError("topup amount is too high") #eror

    def withdraw(self,withdraw__amount):
        if withdraw__amount > self.__balance:
            raise ValueError("balance is not enough")
        self.__balance -= withdraw__amount


account1 = BankAccount("panji")
account1.topup(1000001)
account1.withdraw(50000)
account1.withdraw(60000)

# print(account1.balance) #eror
