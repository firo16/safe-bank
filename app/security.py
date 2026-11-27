from pwdlib import PasswordHash
from datetime import datetime, timedelta, UTC
from app.config import settings

import jwt


def decode_access_token(token:str):
    payload = jwt.decode(
        token,
        settings.secret_key,
        algorithms=['HS256']
    )

    return payload



def create_access_token(user_id: int):
    expire = datetime.now(UTC) + timedelta(
        minutes=settings.access_token_minutes
    )

    payload = {
        'sub': str(user_id),
        'exp': expire,
    }

    token = jwt.encode(
        payload,
        settings.secret_key,
        algorithm='HS256'
    )
    return token



password_hasher = PasswordHash.recommended()


def hash_password(password):
    return password_hasher.hash(password)

def verify_password(
        password: str,
        password_hash:str
) -> bool:
    return password_hasher.verify(
        password,
        password_hash
    )

ALGORITHM = 'HS256'

'''
if __name__ == '__main__':
    token = create_access_token(5)

    print(token)

    print(
        decode_access_token(token)
    )
'''
