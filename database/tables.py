from database.databaseConnection import get_connection, get_cursor

def create_tables(): 
    
    account_table = """
    CREATE TABLE IF NOT EXISTS ACCOUNTS (
        ACCOUNT_NO INTEGER PRIMARY KEY AUTOINCREMENT,
        PASSWORD TEXT NOT NULL
    );
    """

    users_table = """
    CREATE TABLE IF NOT EXISTS USERS (
        USER_ID INTEGER PRIMARY KEY AUTOINCREMENT,
        ACCOUNT_NUMBER INTEGER NOT NULL,
        USERNAME TEXT NOT NULL,
        EMAIL TEXT NOT NULL UNIQUE,
        AMOUNT REAL DEFAULT 0,
        FOREIGN KEY (ACCOUNT_NUMBER) REFERENCES ACCOUNTS(ACCOUNT_NO)
    );
    """

    transactions_table = """
    CREATE TABLE IF NOT EXISTS TRANSACTIONS (
        TRANSACTION_ID INTEGER PRIMARY KEY AUTOINCREMENT,
        ACCOUNT_NUMBER INTEGER NOT NULL,
        TRANSACTION_TYPE TEXT NOT NULL,
        AMOUNT REAL NOT NULL,
        TIMESTAMP DATETIME DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (ACCOUNT_NUMBER) REFERENCES ACCOUNTS(ACCOUNT_NO)
    );
    """

    get_cursor().execute(account_table)
    get_cursor().execute(users_table)
    get_cursor().execute(transactions_table)
    get_connection().commit()
    print("Tables created successfully!")
