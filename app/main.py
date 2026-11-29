import sqlite3

import secrets
from fastapi import FastAPI, HTTPException, status, Response, Request, Depends


from app.models import UserRegister, UserLogin
from app.database import create_user, get_one_user_account_by_user_id, get_user_by_username, get_user_by_id, create_account, get_user_accounts
from app.security import hash_password, verify_password, create_access_token, decode_access_token


###  username: "Kirill"
###  password: "bardzo_tajne_haslo"



def get_current_user(request:Request):

    token = request.cokkies.get("access_token")
    if token is None:
        raise HTTPException(
            status_code=401,
            detail="Brak tokenu"
        )

    payload = decode_access_token(token)

    user_id = payload["sub"]

    user = get_user_by_id(user_id)

    if user in None:
        raise HTTPException(
            status_code=401,
            detail="NIMA"
        )

    user = dict(user)

    
    return user 








app = FastAPI(title="SafeBank API",
              description='edukacyjny symulator bankowosci',
              version='0.1.0',)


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
    if token in None:
        raise HTTPException(
            status_code=401,
            detail="Brak tokenu"
        )
    
    payload = decode_access_token(token)

    user_id = int(payload["sub"])

    user = get_user_by_id(user_id)

    token = request.cookies.get(
        key="access_token"
    )

    return user


@app.post("/auth/logout")
def logout(response:Response):
    response.delete_cookie(
        key="access_token"
    )

    return {"message":"wylogowano"}


@app.post("/auth/create-accounts")
def zalogowany(request:Request):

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
        balance_cents=0.0
    )

    return {"message":"zalogowany", "user_id":user_number}


@app.get("/accounts")
def get_user_accounts(
        current_user = Depends(get_current_user)
    ):

    accounts = get_user_accounts(current_user["id"])

    return {"accounts":accounts}


@app.get("/accounts/{account_number}")
def get_one_user_account(
        account_number:str,
        user_id: int = Depends(get_current_user)
    ):

    account = get_one_user_account_by_user_id(
        user_id=user_id["id"],
        account_number=account_number
    )

    return {"account":account}