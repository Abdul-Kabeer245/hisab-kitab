from decimal import Decimal
from models.account import Account
from sqlalchemy.orm import Session
from enums.account import AccountType

def create(db:Session, *, user_id:int , name:str, account_type: AccountType, currency:str ="PKR", opening_balance:Decimal =Decimal("0.00")) -> Account:
    new_account = Account(user_id=user_id, name=name, account_type=account_type, currency=currency, opening_balance=opening_balance)
    db.add(new_account)
    db.commit()
    db.refresh(new_account)
    return new_account

def get_by_id(db:Session, account_id: int, user_id:int )-> Account|None:
    return db.query(Account).filter(Account.user_id == user_id, Account.id == account_id).first()

def list_for_user(db:Session, user_id:int , include_inactive:bool = False)-> list[Account]:
    q = db.query(Account).filter(Account.user_id == user_id)

    if not include_inactive:
        q = q.filter(Account.is_active.is_(True))
    return q.order_by(Account.created_at).all()

def update(db:Session, account_id: int, user_id:int, *, name:str|None =None, account_type:AccountType|None=None, currency:str|None=None, is_active:bool|None=None)->Account|None:
    account = get_by_id(db, account_id, user_id)
    
    if not account:
        return None

    attributes = {
        "name": name,
        "account_type": account_type,
        "currency": currency,
        "is_active": is_active
    }

    for field, value in attributes.items():
        if value is not None:
            setattr(account, field, value)

    db.commit()
    db.refresh(account)
    return account

def deactivate(db:Session, account_id:int, user_id:int)->bool:
    account = get_by_id(db, account_id, user_id)
    if not account:
        return False
    account.is_active = False
    db.commit()
    return True