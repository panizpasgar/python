class BankAccount:

    
    def __init__(self, owner, balance):
        self.owner = owner        
        self.__balance = balance  

    
    def deposit(self, amount):
        self.__balance += amount
        print("Deposited:", amount)

   
    def get_balance(self):
        return self.__balance

    
    def __secret(self):
        print("This is private")


account = BankAccount("Ali", 1000)

print("Owner:", account.owner)

account.deposit(500)

print("Balance:", account.get_balance())
print|("hello world")
