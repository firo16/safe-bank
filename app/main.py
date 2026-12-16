import sqlite3

import secrets
from fastapi import FastAPI, HTTPException, status, Response, Request, Depends
from fastapi.middleware.cors import CORSMiddleware


from app.models import UserRegister, UserLogin, TransferRequest, DepositRequest, AccountDeleteRequest,AccountCreateRequest
from app.database import (create_user, get_one_user_account_by_user_id, get_user_by_username,
get_user_by_id, create_account, get_account_by_account_number,deposit_money_by_account_number,
money_transaktion,add_transaktion,get_user_transactions_by_account_id,get_accounts_by_user_id,
delete_account_by_id,get_all_users,delete_user_by_username)
from app.security import hash_password, verify_password, create_access_token, decode_access_token




app = FastAPI(title="SafeBank API",
              description='edukacyjny symulator bankowosci',
              version='0.1.0',)




origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


###  username: "admin"
###  password: "rulon1808"
###  email:  "k.kir4a@gmail.com"



def get_current_user(request:Request):

    token = request.cookies.get("access_token")
    if token is None:
        raise HTTPException(
            status_code=401,
            detail="Brak tokenu"
        )   

    payload = decode_access_token(token)

    user_id = payload["sub"]

    user = get_user_by_id(user_id)

    if user is None:
        raise HTTPException(
            status_code=401,
            detail="NIMA"
        )

    user = dict(user)

    
    return user 




#### DO usuniecia, dla testow

@app.get("/all/users")
def get_users():

    users = get_all_users()

    if users is None:
        raise HTTPException(
            status_code=404,
            detail="Nie znaleziono uzytkownikow"
        )
    
    return users

####  END DO usuniecia, dla testow



'''

@app.post("/password/check")
def password_check(
        data: TransactionRequest,
        current_user:str = Depends(get_current_user)
                   ):


    user = get_user_by_username(current_user["username"])


    if current_user is None or user is None:
        raise HTTPException(
            status_code=401,
            detail="Nie zalogowany"
        )

    if not verify_password(data.password, user["password_hash"]):
        raise HTTPException(
            status_code=401,
            detail="Niepoprawne haslo"
        )

    if not current_user["is_active"]:
            raise HTTPException(
                status_code=403,
                detail="Konto jest nieaktywne"
            ) 

    return {"message":"poprawne haslo"}




'''

@app.post(
    '/auth/register',
    status_code=status.HTTP_201_CREATED
)
def register(user: UserRegister):
    password_hash = hash_password(user.password)

    try:
        created_user = create_user(
            username=user.username,
            email=user.email,
            password_hash=password_hash,
        )
    except sqlite3.IntegrityError:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail='username lub email jest juz zajety'
        )
    return created_user




@app.post('/auth/login')
def user_login(data: UserLogin,
               response: Response):

    user = get_user_by_username(data.username)
    if user is None:
        raise HTTPException(
            status_code=401,
            detail='unathourised'
        )
    if not verify_password(data.password, user['password_hash']):
        raise HTTPException(
            status_code=401,
            detail='unathourised'
    )

    if not user["is_active"]:
        raise HTTPException(
            status_code=403,
            detail="Konto jest nieaktywne"
        )

    access_token = create_access_token(
        user["id"]
    )

    response.set_cookie(
        key="access_token",
        value=access_token,
        httponly=True,
        secure=False,
        samesite="lax",
        max_age=15 * 60,
    )

    return {'message':"zalogowano pomyślnie"}



@app.get("/test-token")
def test_token():

    token = create_access_token(1)
    payload = decode_access_token(token)

    return payload



@app.get("/users/me")
def get_current_user(request: Request):

    token = request.cookies.get("access_token")
    if token is None:
        raise HTTPException(
            status_code=401,
            detail="Brak tokenu"
        )
    
    payload = decode_access_token(token)

    user_id = int(payload["sub"])

    user = get_user_by_id(user_id)

    token = request.cookies.get(
        "access_token"
    )

    return user


@app.post("/auth/logout")
def logout(response:Response):
    response.delete_cookie(
        key="access_token"
    )

    return {"message":"wylogowano"}


@app.post("/auth/create-accounts")
def zalogowany(
    data: AccountCreateRequest,
    request:Request
               ):

    token = request.cookies.get("access_token")

    if token is None:
        raise HTTPException(
            status_code=401,
            detail="nie zalogowany"
        )

    payload = decode_access_token(token)

    user_number = create_account(
        owner_id=payload["sub"],
        account_number=f"PL{secrets.randbelow(999999999):09d}",
        account_name=data.account_name
    )

    return {"message":"zalogowany", "user_id":user_number}


@app.get("/accounts")
def get_users_accounts(
        current_user = Depends(get_current_user)
    ):
    print(current_user)
    accounts = get_accounts_by_user_id(str(current_user["id"]))

    return {"accounts":accounts}


@app.get("/accounts/one")
def get_one_user_account(
        account_id:str,
        user_id: int = Depends(get_current_user)
    ):

    account = get_one_user_account_by_user_id(
        user_id=user_id["id"],
        account_id=account_id
    )

    return {"account":account}






@app.post("/accounts/deposit")
def deposit(
            data: DepositRequest,
            current_user:str = Depends(get_current_user)
        ):


    ##sprawdzenie kąta

    account = get_account_by_account_number(data.account_number)

    if account is None or current_user["id"] != account["owner_id"]:
        raise HTTPException(
            status_code=401,
            detail='NIMA przelewu'
        )

    ## Sam deposit

    amount_of_deposit = data.transaktion_amount

    account_deposit = deposit_money_by_account_number(
        data.account_number,
        amount_of_deposit
    )

    if account_deposit is None:
        raise HTTPException(
            status_code=401,
            detail="NIMA przelewu, nie znaleziono kąta"
        )

    return {"message":"deposit udany"}


'''@app.post("/accounts/withdraw")
def withdraw(
    data: DepositRequest,
    current_user:str = Depends(get_current_user)
):

### sprawdzenie kąta

    account = get_account_by_account_number(data.account_number)
    
    if account is None or current_user["id"] != account["owner_id"]:
        raise HTTPException(
            status_code=401,
            detail='NIMA przelewu'
        )

### sam withdraw

    amount_of_withdraw = data.transaktion_amount

    
    account_deposit = deposit_money_by_account_number(
        data.account_number,
        amount_of_withdraw
    )
    
    if account_deposit is None:
        raise HTTPException(
            status_code=401,
            detail="NIMA przelewu, nie znaleziono kąta"
        )
    
    return deposit
    
'''

@app.post("/accounts/transfer")
def transaktion(data: TransferRequest,
                current_user:str = Depends(get_current_user)
                ):

    user_account = get_account_by_account_number(data.client_account_number)
    target_account = get_account_by_account_number(data.target_account_number)

    user = get_user_by_username(current_user["username"])


    if not verify_password(data.password, user["password_hash"]):
        raise HTTPException(
            status_code=401,
            detail="Niepoprawne haslo"
        )

    if user_account is None or target_account is None:
        raise HTTPException(
            status_code='401',
            detail='nie ma kata'
        )

    if user_account["owner_id"] != current_user["id"]:
            raise HTTPException(
                status_code='401',
                detail="zle kato"
            )

    if user_account["account_number"] == target_account["account_number"]:
        raise HTTPException(
            status_code=403,
            detail="przelew na wlasne kato"
        )

    if user_account["balance_cents"] < data.transaktion_amount:
        raise HTTPException(
            status_code=401,
            detail='Niewystarczajace saldo'
        )

    udane = money_transaktion(
        user_account["account_number"],
        data.transaktion_amount,
        target_account["account_number"]
    )

    if udane is not True:
        raise HTTPException(
            status_code=500,
            detail="INTERNAL SERVER ERROR"
        )

    add_transaktion(
        user_account["id"],
        target_account["id"],
        data.transaktion_amount,
        data.transaktion_title
    )

    return {"message":"transakcja udana"}


@app.get("/transaktions")
def get_transaktions(
    current_account_id
    ):

    transakcje = get_user_transactions_by_account_id(current_account_id)

    if transakcje is None:
        raise HTTPException(
            status_code=404,
            detail="Nie znaleziono transakcji"
        )

    return transakcje


@app.delete("/accounts/{account_id}")
def delete_account(
    data: AccountDeleteRequest,
    current_user:str = Depends(get_current_user)
):
    user_account_number = data.account_number

    deleted_rows = delete_account_by_id(
        current_user["id"],
        user_account_number
    )

    if deleted_rows != 1:
        raise HTTPException(
            status_code=404,
            detail="Nie znaleziono konta"
        )

    return {"message":"Konto usunięte"}


@app.delete("/delete/user/{username}")
def delete_user(
    username:str,
):
    deleted_rows = delete_user_by_username(username)

    if deleted_rows != 1:
        raise HTTPException(
            status_code=404,
            detail="Nie znaleziono uzytkownika"
        )

    return {"message":"Uzytkownik usuniety"}