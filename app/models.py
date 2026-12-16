from pydantic import BaseModel, Field



class UserRegister(BaseModel):

    username: str= Field(
        min_length=3,
        max_length=40,
    )
    email: str = Field(
        min_length=5,
        max_length=100,
    )
    password: str = Field(
        min_length=8,
        max_length=50,
    )

class UserLogin(BaseModel):

    username: str=Field(
        min_length=3,
        max_length=40,
    )

    password: str= Field(
        min_length=8,
        max_length=50,
    )

class DepositRequest(BaseModel):

    account_number: str=Field(
        min_lenght=5,
        max_lenght=50,
    )

    transaktion_amount: int=Field(
        gt = 0,
        lt = 1_000_000_000,
    )

class TransferRequest(BaseModel):

    target_account_number: str=Field(
        min_lenght=5,
        max_lenght=50,
    )

    client_account_number: str=Field(
        min_lenght=5,
        max_lenght=50,
    )

    transaktion_amount: int=Field(
        gt = 0,
        lt = 1_000_000_000,
    )

    transaktion_title: str=Field(
        min_lenght=1,
        max_lenght=80,
    )

    password: str=Field(
            min_lenght=8,
            max_lenght=50,
    )

class AccountDeleteRequest(BaseModel):

    account_number: str=Field(
        min_lenght=5,
        max_lenght=50,
    )

class AccountCreateRequest(BaseModel):

    account_name: str=Field(
        min_lenght=3,
        max_length=50
    )