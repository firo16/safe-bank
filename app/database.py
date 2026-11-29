import sqlite3


NAZWA_BAZY_USERS = 'uzytkownicy.db'
NAZWA_BAZY_ACCOUNTS = 'konta.db'

def create_tabel_users():
    with sqlite3.connect(NAZWA_BAZY_USERS) as polaczenie:
        kursor = polaczenie.cursor()

        kursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id integer PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            is_active INTEGER NOT NULL DEFAULT 1
            )""")



def create_user(
        username:str,
        email:str,
        password_hash:str
):
    with sqlite3.connect(NAZWA_BAZY_USERS) as polaczenie:
        polaczenie.row_factory = sqlite3.Row
        kursor = polaczenie.cursor()

        kursor.execute("""
        INSERT INTO users
        (username, email, password_hash)
        VALUES(?, ?, ?)
        """,(username,email,password_hash)
        )
        user_id = kursor.lastrowid
        kursor.execute(
            """
            SELECT
            id,
            username,
            email,
            created_at,
            is_active
            FROM users
            WHERE id = ?
            """,(user_id,)
        )

        rekord = kursor.fetchone()
        user = dict(rekord)
        user["is_active"] = bool(user["is_active"])
    return user


def get_user_by_username(username:str):
    with sqlite3.connect(NAZWA_BAZY_USERS) as polaczenie:
        polaczenie.row_factory = sqlite3.Row
        kursor = polaczenie.cursor()

        kursor.execute("""
        SELECT id,
        username,
        email,
        password_hash,
        is_active
        FROM users
        WHERE username = ?
        """,(username,)
        )

        user = kursor.fetchone()
    if user is None:
        return None
    user = dict(user)
    user["is_active"] = bool(user["is_active"])

    return user

def get_user_by_id(user_id:int):
    with sqlite3.connect(NAZWA_BAZY_USERS) as polaczenie:
        polaczenie.row_factory = sqlite3.Row
        kursor = polaczenie.cursor()

        kursor.execute("""
        SELECT id,
        username,
        email,
        is_active
        FROM users
        WHERE id = ?
        """,(user_id,)
        )

        user = kursor.fetchone()
    if user is None:
        return None
    user = dict(user)
    user["is_active"] = bool(user["is_active"])

    return user




def create_tabel_accounts():
    with sqlite3.connect(NAZWA_BAZY_ACCOUNTS) as polaczenie:
        kursor = polaczenie.cursor()

        kursor.execute("""
        CREATE TABLE IF NOT EXISTS accounts (
            id integer Primary Key AUTOINCREMENT,
            owner_id integer NOT NULL,
            account_number TEXT UNIQUE NOT NULL,
            balance_cents integer NOT NULL DEFAULT 0,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (owner_id) REFERENCES users(id)
        )""")

def create_account(
        owner_id:int,
        account_number:str,
        balance_cents:int
    ):

    with sqlite3.connect(NAZWA_BAZY_ACCOUNTS) as polaczenie:
        polaczenie.row_factory = sqlite3.Row
        kursor = polaczenie.cursor()

        kursor.execute("""
        INSERT INTO accounts
        (owner_id,
        account_number,
        balance_cents)
        VALUES(?, ?, ?)
        """,(owner_id,account_number,balance_cents)
    )

    account_id = kursor.lastrowid

    return account_id


def get_accounts_by_user_id(user_id:int):
    with sqlite3.connect(NAZWA_BAZY_ACCOUNTS) as polaczenie:
        polaczenie.row_factory = sqlite3.Row
        kursor = polaczenie.cursor()

        kursor.execute("""
        SELECT 
        id,
        account_number,
        balance_cents
        FROM accounts
        WHERE owner_id = ?
        """,(user_id,)
        )

        accounts = kursor.fetchall()


        return [dict(account) for account in accounts]

def get_one_user_account_by_user_id(user_id:int, account_number:str):
    with sqlite3.connect(NAZWA_BAZY_ACCOUNTS) as polaczenie:
        polaczenie.row_factory = sqlite3.Row
        kursor = polaczenie.cursor()

        kursor.execute("""
        SELECT
        id,
        owner_id,
        account_number,
        balance_cents
        FROM accounts
        WHERE owner_id = ? AND account_number = ?""",
        (user_id, account_number)
        )

        account = kursor.fetchone()

        if account is None:
            return None

        account = dict(account)

        return account
        


create_tabel_users()
create_tabel_accounts()