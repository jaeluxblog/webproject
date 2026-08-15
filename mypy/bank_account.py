class BalanceException(Exception):
    pass

class BankAccount:
    def __init__(self, initialAmount, acctName):
        self.balance = initialAmount
        self.name = acctName

        print(f"\nAccount '{self.name}' created.\nBalance = ${self.balance:.2f}")
        def getBalance(self):
            print(f"\nAccount '{self.name}' balance = ${self.balance:.2f}")

            def deposit(self, amount):
                self.balance = self.balance + amount
                print("\nDeposit complete.")
                self.getBalance()

                def viableTransaction(self, amount):
                    if self.balance >= amount:
                        return
                    else:
                        raise BalanceException(
                            f"\nSorry, account '{self.name}' only has a balance of ${self.balance:.2f}"

                        )
                    def withdraw(self, amount):
                        try:
                            self,viableTransaction(amount)
                            self.balance = self.balance - amount
                            print("\nWithdraw complete.")
                            self.getBalance()
                        except BalanceException as error:
                            print(f'\nWithdraw interruption:{error}')


                            def trnasfer (self, amount, account):
                                try:
                                    print('\n********\n\nBeginning Transfer..📡')
                                    slef,viableTransaction(amount)
                                    self.withdraw(amount)
                                    account.deposit(amount)
                                    print('\nTransfer complete! ✔\n\n********')
                                except BalanceException as error:
                                    print(f'Transfer interrupted. 🌈 {error}')

                                class InterestRewardsAcct(BankAccount):
                                 def deposit(self, amount):
                                    self.balance = self.balance + (amount * 1.07)
                                    print("\nDeposit complete.")
                                    self.getBalance()
                    class SavingsAcct(InterestRewardsAcct):
                        def __int__(self, initialAmount, acctName):
                         super().__init__(initialAmount, acctName)
                         self.fee = 10
                         
                    def withdraw(self, amount):
                        try:
                            self.viableTransaction(amount + self.fee)
                            self.balance = self.balance - (amount + self.fee)
                            print("\nWithdraw complete.")
                            self.getBalance()
                        except BalanceException as error:
                            print(f'\nWithdraw interrupted:{eror}')
                     

            