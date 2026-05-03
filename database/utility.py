from database.databaseConnection import get_connection, get_cursor
# checking account stsatus
def checkAccountStatus(account_no:int):
    try:
        # check account is exists or not
        check_account_query = "SELECT 1 FROM ACCOUNTS WHERE ACCOUNT_NO = ?;"
        get_cursor().execute(check_account_query, (account_no,))
        check_account_status = get_cursor().fetchall()
        if check_account_status:
            return True
        else:
            return False
        
    except Exception as e: 
        return f"Something wrong in database/utility.checkAccountStatus: {e}"
    
#creating function for get amount from database
def getAmountFromDB(account_no:int):
    try:
        get_amount_query= """SELECT AMOUNT FROM USERS 
                        WHERE ACCOUNT_NUMBER = ?;"""
        get_cursor().execute(get_amount_query,(account_no,))
        current_amount = get_cursor().fetchone()[0]
        return current_amount
    except Exception as e:
        return f"Something wrong in database/utility.getAmountFromDB: {e}"
    
# updating amount in database
def setAmountInDB(account_no:int, amount:int, trans_amount:int, transaction_type:str=None):
    try:
        update_amount_query = """UPDATE USERS SET AMOUNT = ? 
                                WHERE ACCOUNT_NUMBER = ?;"""
        get_cursor().execute(update_amount_query, (amount, account_no))
        # updating transaction table
        if transaction_type:
            insert_transaction_query = """INSERT INTO TRANSACTIONS
                                        (ACCOUNT_NUMBER, TRANSACTION_TYPE, AMOUNT)
                                        VALUES (?, ?, ?);"""
            get_cursor().execute(insert_transaction_query, (account_no, transaction_type, trans_amount))
        get_connection().commit()
    except Exception as e:
        return f"Something wrong in database/utility.setAmountInDB: {e}"