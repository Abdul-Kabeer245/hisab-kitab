from enum import Enum

class AccountType(str, Enum):
    SAVINGS = "savings"
    CHECKING = "checking"
    CASH = "cash"
    CREDIT = "credit"
    WALLET = "wallet"