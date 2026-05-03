from database.databaseConnection import get_cursor
from database.utility import checkAccountStatus

# creating class for ministatement
class Ministatement:
    def __init__(self):
        pass
    def get_ministatement(self, account_no:int):
        try:
            # check account is exists or not in database
            if checkAccountStatus(account_no= account_no):
                # get last 5 transactions from database
                get_transactions_query = """SELECT * FROM TRANSACTIONS
                                            WHERE ACCOUNT_NUMBER = ?
                                            ORDER BY TIMESTAMP DESC
                                            LIMIT 10;"""
                get_cursor().execute(get_transactions_query, (account_no,))
                transactions = get_cursor().fetchall()
                return transactions
            else:
                return []  # Return empty list instead of string
        except Exception as e:
            print(f"Something wrong in database/ministatement.get_ministatement: {e}")
            return []
