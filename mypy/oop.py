from bank_account import *

Jeremiah = BankAccount(1000, "Jeremiah")
Sara =   BankAccount(2000, "Sara")

Jeremiah.getBalance()
Sara.getBalance()

Sara.deposit(700)
Jeremiah.withdraw(200)

Jeremiah.transfer(1000, Sara)
Jeremiah.withdraw(300, Sara)

John =  InterestRewardsAcct(1000, "John")
John.getBalance()

John.deposit(100)

John.transfer(100,Jeremiah)

Drake = SavingsAcct(1000, "Drake")

Drake.getBalance()

Drake.deposit(300)

Drake.transfer(1000, Sara)