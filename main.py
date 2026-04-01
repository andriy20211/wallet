from wallet import EWallet
from wallet_utils import TransactionError, AuthError

def main():
    user_name = "User"
    my_wallet = EWallet(user_name)
    print(f"Гаманець створено для користувача: {user_name}")

    # 1. Спроба зняти з заблокованого гаманця
    print("\nСпроба зняти кошти з заблокованого гаманця...")
    try:
        my_wallet.withdraw(100)
    except AuthError as e:
        print(f"Помилка доступу: {e}")

    # 2. Розблокування та успішне поповнення
    print("\nРозблокування гаманця...")
    my_wallet.unlock()
    
    try:
        my_wallet.deposit(500)
    except TransactionError as e:
        print(f"Помилка транзакції: {e}")

    # 3. Спроба зняти більше, ніж є
    try:
        my_wallet.withdraw(600)
    except TransactionError as e:
        print(f"Помилка транзакції: {e}")

    # 4. Спроба некоректного поповнення
    try:
        my_wallet.deposit(-50)
    except TransactionError as e:
        print(f"Помилка транзакції: {e}")

if __name__ == "__main__":
    main()