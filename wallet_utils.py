import functools

# --- Власні винятки ---
class TransactionError(Exception):
    """Базовий клас для помилок транзакцій"""
    pass

class InsufficientFundsError(TransactionError):
    """Недостатньо коштів"""
    pass

class InvalidAmountError(TransactionError):
    """Некоректна сума (<= 0)"""
    pass

class AuthError(Exception):
    """Помилка авторизації/доступу"""
    pass

# --- Декоратори ---

def log_operation(func):
    """Декоратор для логування викликів методів"""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        method_args = args[1:]
        print(f"[LOG]: Виконується операція {func.__name__} з аргументами {method_args}")
        return func(*args, **kwargs)
    return wrapper

def require_unlocked(func):
    """Декоратор для перевірки, чи розблоковано гаманець"""
    @functools.wraps(func)
    def wrapper(self, *args, **kwargs):
        if not self.is_unlocked:
            raise AuthError("Операція відхилена: гаманець заблоковано!")
        return func(self, *args, **kwargs)
    return wrapper