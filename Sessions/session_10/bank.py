class BankAccount:
    def __init__(self, account_number, balance):
        self._account_number = account_number
        self._balance = balance

    def _withdraw(self, amount):
        if amount <= self._balance:
            self._balance -= amount

    def _deposit(self, amount):
        self._balance += amount

    def get_balance(self):
        return self._balance

    def transaction(self, transaction_type, amount):
        if transaction_type == 'withdraw':
            self._withdraw(amount)
        elif transaction_type == 'deposit':
            self._deposit(amount)
        else:
            pass
