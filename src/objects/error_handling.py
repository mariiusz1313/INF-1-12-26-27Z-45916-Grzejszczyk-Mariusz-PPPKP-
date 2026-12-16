class InvalidAmountError(ValueError):
    # No extra code is needed here.
    pass
class InsufficientFundsError(ValueError):
    # No extra code is needed here.
    pass
class BankAccount:
    def __init__(self, balance=0):
        # Save the balance in the account.
        if balance < 0:
            raise InvalidAmountError("Saldo poczatkowe nie może być ujemne.")
        self.balance = balance

    def get_balance(self):
        # Return the current balance.
        return self.balance

    def deposit(self, amount):
        # Raise InvalidAmountError if amount is not positive.
        if amount <= 0:
            raise InvalidAmountError("Kwota wpłąty musi być większa od zera.")
        # Add amount to the balance.
        self.balance += amount

    def withdraw(self, amount):
        # Raise InvalidAmountError if amount is not positive.
        if amount <= 0:
            raise InvalidAmountError("Kwota wołaty musi być większa od zera.")
        # Raise InsufficientFundsError if amount is greater than the balance.
        if amount > self.balance:
            raise InsufficientFundsError("Brak wystarczających środków na koncie")
        # Subtract amount from the balance.
        self.balance -= amount
        
