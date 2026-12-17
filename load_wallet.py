"""Class definitions for the Cellphone Load Wallet."""


class Wallet:
    """Base class: keeps the owner and protects the balance (encapsulation)."""

    def __init__(self, owner_name, balance=0):
        if balance < 0:
            raise ValueError("Starting balance cannot be negative.")
        self.owner_name = owner_name
        self.__balance = balance  # private: changed only through methods

    @property
    def balance(self):
        return self.__balance

    def _add(self, amount):
        self._check_amount(amount)
        self.__balance += amount

    def _deduct(self, amount):
        self._check_amount(amount)
        if amount > self.__balance:
            raise ValueError("Insufficient balance.")
        self.__balance -= amount

    @staticmethod
    def _check_amount(amount):
        # Written this way so that "nan" and "inf" are also rejected
        if not 0 < amount < float("inf"):
            raise ValueError("Amount must be greater than zero.")


class LoadWallet(Wallet):
    """A prepaid load wallet. Inherits from Wallet."""

    SERVICE_FEE = 5  # charge for sending to a different network

    def __init__(self, owner_name, mobile_number, balance=0):
        if not self.is_valid_number(mobile_number):
            raise ValueError("Use an 11-digit number starting with 09.")
        super().__init__(owner_name, balance)
        self.mobile_number = mobile_number

    @staticmethod
    def is_valid_number(number):
        return len(number) == 11 and number.isdigit() and number.startswith("09")

    def _check_recipient(self, number):
        if not self.is_valid_number(number):
            raise ValueError("Use an 11-digit number starting with 09.")
        if number == self.mobile_number:
            raise ValueError("You cannot send load to your own number.")

    def top_up(self, amount):
        self._add(amount)

    def send_load(self, number, amount):
        """Send to the same network (no fee)."""
        self._check_recipient(number)
        self._deduct(amount)

    def send_with_fee(self, number, amount):
        """Send to a different network (amount plus service fee)."""
        self._check_recipient(number)
        self._check_amount(amount)
        self._deduct(amount + self.SERVICE_FEE)

    def show_balance(self):
        print(f"\nOwner  : {self.owner_name}")
        print(f"Number : {self.mobile_number}")
        print(f"Balance: PHP {self.balance:.2f}")
