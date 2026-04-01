from wallet_utils import log_operation, require_unlocked, InvalidAmountError, InsufficientFundsError

class EWallet:
    def __init__(self, owner):
        self.owner = owner
        self._balance = 0
        self.is_unlocked = False

    def unlock(self):
        self.is_unlocked = True
        print(f"Гаманець {self.owner} розблоковано.")

    def lock(self):
        self.is_unlocked = False
        print(f"Гаманець {self.owner} заблоковано.")

    def get_balance(self):
        return self._balance

    @log_operation
    def deposit(self, amount):
        if amount <= 0:
            raise InvalidAmountError("Сума операції повинна бути більшою за нуль!")
        self._balance += amount
        print(f"Баланс поповнено. Поточний баланс: {self._balance}")

    @log_operation
    @require_unlocked
    def withdraw(self, amount):
        if amount <= 0:
            raise InvalidAmountError("Сума операції повинна бути більшою за нуль!")
        if amount > self._balance:
            raise InsufficientFundsError(f"Недостатньо коштів на рахунку! Поточний баланс: {self._balance}")
        
        self._balance -= amount
        print(f"Зняття успішне. Залишок: {self._balance}")