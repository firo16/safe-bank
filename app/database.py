import sqlite3


NAZWA_BAZY_USERS = "uzytkownicy.db"
NAZWA_BAZY_ACCOUNTS = "konta.db"
NAZWA_BAZY_TRANSACTIONS = "transactions.db"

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
            account_name TEXT NOT NULL,
            owner_id integer NOT NULL,
            account_number TEXT UNIQUE NOT NULL,
            balance_cents integer NOT NULL DEFAULT 0,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (owner_id) REFERENCES users(id)
        )""")

def create_account(
        owner_id:int,
        account_number:str,
        account_name:str
    ):

    with sqlite3.connect(NAZWA_BAZY_ACCOUNTS) as polaczenie:
        polaczenie.row_factory = sqlite3.Row
        kursor = polaczenie.cursor()

        kursor.execute("""
        INSERT INTO accounts
        (owner_id,
        account_number,
        account_name)
        VALUES(?, ?, ?)
        """,(owner_id,account_number,account_name)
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
        account_name,
        balance_cents
        FROM accounts
        WHERE owner_id = ?
        """,(user_id,)
        )

        accounts = kursor.fetchall()


        return [dict(account) for account in accounts]

def get_one_user_account_by_user_id(user_id:int, account_id:int):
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
        WHERE owner_id = ? AND id= ?""",
        (user_id, account_id)
        )

        account = kursor.fetchone()

        if account is None:
            return None

        account = dict(account)

        return account
        
def get_account_by_account_number(account_number: str):
    with sqlite3.connect(NAZWA_BAZY_ACCOUNTS) as polaczenie:
        polaczenie.row_factory = sqlite3.Row
        kursor = polaczenie.cursor()

        kursor.execute("""
        SELECT *
        FROM accounts
        WHERE account_number = ?"""
        ,(account_number,))

        account = kursor.fetchone()

        if account is None:
            return None

        account = dict(account)

        return account


def deposit_money_by_account_number(
        account_number:str,
        amount: int
    ):

    with sqlite3.connect(NAZWA_BAZY_ACCOUNTS) as polaczenie:
        polaczenie.row_factory = sqlite3.Row
        kursor = polaczenie.cursor()

        kursor.execute("""
        UPDATE accounts
        SET balance_cents = balance_cents + ?
        WHERE account_number = ?
        """,
        (amount,account_number)
        )

    return True

def withdraw_money_by_account_number(
        account_number: str,
        amount:int
):
    with sqlite3.connect(NAZWA_BAZY_ACCOUNTS) as polaczenie:
        polaczenie.row_factory = sqlite3.Row
        kursor = polaczenie.cursor()

        kursor.execute("""
        UPDATE accounts
        SET balance_cents = balance_cents - ?
        WHERE account_number = ?
        """,
        (amount,account_number)
        )
    return True



def money_transaktion(
        user_account_number:str,
        amount:int,
        target_account_number:str
):
    
     
    with sqlite3.connect(NAZWA_BAZY_ACCOUNTS) as polaczenie:
        kursor = polaczenie.cursor()

        try:
            kursor.execute("BEGIN")

            ###  user chages

            kursor.execute("""
            UPDATE accounts
            SET balance_cents = balance_cents - ?
            WHERE account_number = ?
            """,
            (amount,user_account_number)
            )

            kursor.execute("""
            UPDATE accounts
            SET balance_cents = balance_cents + ?
            WHERE account_number = ?
            """,
            (amount,target_account_number)
            )
            polaczenie.commit()

        except Exception:
            polaczenie.rollback()
            return False


    return True



def create_tabel_transactions():
    with sqlite3.connect(NAZWA_BAZY_TRANSACTIONS) as polaczenie:
        kursor = polaczenie.cursor()

        kursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source_account_id INTEGER NOT NULL,
            target_account_id INTEGER NOT NULL,
            amount_cents INTEGER NOT NULL,
            title TEXT,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (source_account_id) REFERENCES accounts(id),
            FOREIGN KEY (target_account_id) REFERENCES accounts(id)
        )""")    


def add_transaktion(user_id,
                    target_id,
                    amount,
                    title):

    with sqlite3.connect(NAZWA_BAZY_TRANSACTIONS) as polaczenie:
        kursor = polaczenie.cursor()

        kursor.execute("""
        INSERT INTO transactions
        (source_account_id,target_account_id,amount_cents,title)
        VALUES(?,?,?,?)""",
        (user_id,target_id,amount,title)
        )

        transaktion_id = kursor.lastrowid

    return transaktion_id


def get_user_transactions_by_account_id(user_id):
    with sqlite3.connect(NAZWA_BAZY_TRANSACTIONS) as polaczenie:
        polaczenie.row_factory = sqlite3.Row
        kursor = polaczenie.cursor()

        kursor.execute("""
        SELECT *
        FROM transactions
        WHERE source_account_id = ? OR target_account_id = ?
        """,(user_id,user_id)
        )

        rekords = kursor.fetchall()

    if len(rekords) == 0:
        return None

    rekords = [dict(rekord) for rekord in rekords]

    return rekords


def delete_account_by_id(user_id,
                         account_number
                         ):
    with sqlite3.connect(NAZWA_BAZY_ACCOUNTS) as polaczenie:
        kursor = polaczenie.cursor()

        kursor.execute("""
        DELETE FROM accounts
        WHERE owner_id = ? AND account_number = ?
        """,
        (user_id,account_number)
        )

    return kursor.rowcount


def delete_user_by_username(username:str):
    with sqlite3.connect(NAZWA_BAZY_USERS) as polaczenie:
        kursor = polaczenie.cursor()

        kursor.execute("""
        DELETE FROM users
        WHERE username = ?
        """,(username,)
        )

    return kursor.rowcount


def get_all_users():
    with sqlite3.connect(NAZWA_BAZY_USERS) as polaczenie:
        polaczenie.row_factory = sqlite3.Row
        kursor = polaczenie.cursor()

        kursor.execute("""
        SELECT *
        FROM users
        """)

        users = kursor.fetchall()

    if users is None:
        return None
    users = [dict(user) for user in users]

    return users
        
    

create_tabel_users()
create_tabel_accounts()
create_tabel_transactions()