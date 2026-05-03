from database.databaseConnection import get_connection, get_cursor
from database.utility import checkAccountStatus

# creating registe class
class Register:
    def __init__(self):
        pass
    
    def checkEmailExists(self, email: str):
        """Check if email already exists in database"""
        try:
            check_email_query = "SELECT 1 FROM USERS WHERE EMAIL = ?;"
            get_cursor().execute(check_email_query, (email,))
            result = get_cursor().fetchall()
            return len(result) > 0
        except Exception as e:
            return f"Something wrong in database/Register.checkEmailExists: {e}"
    
    def register(self, account_no:int,password:str, username:str, email:str, deposite_amount:int):
        try:
            # check account is exists or not
            check_account_status = checkAccountStatus(account_no)
            if check_account_status:
                return "Account number already exists. Please try with a different account number."
            
            # check email is exists or not
            check_email_status = self.checkEmailExists(email)
            if check_email_status:
                return "Email already exists. Please try with a different email address."
            elif isinstance(check_email_status, str):  # Error occurred
                return check_email_status
            
            else:
                # insert user account details in accounts tables
                insert_account_query = "INSERT INTO ACCOUNTS(ACCOUNT_NO, PASSWORD) VALUES(?, ?);"
                get_cursor().execute(insert_account_query, (account_no, password))
                # insert user details in users table
                insert_user_query = "INSERT INTO users(ACCOUNT_NUMBER, USERNAME, EMAIL, AMOUNT) VALUES(?, ?, ?, ?);"
                get_cursor().execute(insert_user_query, (account_no, username, email, deposite_amount))
                # insert initial deposit transaction in transactions table
                insert_transaction_query = "INSERT INTO TRANSACTIONS(ACCOUNT_NUMBER, TRANSACTION_TYPE,AMOUNT) \
                                        VALUES(?, ?, ?);"    
                get_cursor().execute(insert_transaction_query, (account_no, "Deposite",deposite_amount))
                get_connection().commit() # committing to database
                return "Registration successful and login to run again."
        except Exception as e:
            return f"Something wrong in database/Register.register: {e}"