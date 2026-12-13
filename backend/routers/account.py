from fastapi import APIRouter, Depends, HTTPException, status
from database import get_db
from schemas.account import AccountResponse, AccountCreate, AccountUpdate
from sqlalchemy.orm import Session
from dependencies.auth import get_current_user
from models.user import User
from repositories import account as account_repo


router = APIRouter(prefix = "/accounts", tags = ["Account"])

@router.post("", response_model = AccountResponse, status_code = status.HTTP_201_CREATED)
def create_account(body: AccountCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    account = account_repo.create(db, user_id = current_user.id, name = body.name, account_type = body.account_type, currency=body.currency, opening_balance = body.opening_balance)
    return account

@router.get("", response_model = list[AccountResponse])
def get_accounts(include_inactive: bool = False, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    accounts = account_repo.list_for_user(db, user_id = current_user.id, include_inactive = include_inactive)
    return accounts

@router.get('/{account_id}', response_model = AccountResponse)
def get_account(account_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    account = account_repo.get_by_id(db, account_id, current_user.id)
    if not account:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = "Account not found")
    return account

@router.patch("/{account_id}", response_model = AccountResponse)
def update_account(account_id: int, body: AccountUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    account = account_repo.update(db, account_id=account_id, user_id=current_user.id, **body.model_dump(exclude_unset=True))
    if not account:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = "Account not found")
    return account

@router.delete("/{account_id}", status_code = status.HTTP_204_NO_CONTENT)
def delete_account(account_id:int, db: Session=Depends(get_db), current_user: User = Depends(get_current_user)):
    success = account_repo.deactivate(db, account_id = account_id, user_id = current_user.id)
    if not success:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = "Account not found")

    return None