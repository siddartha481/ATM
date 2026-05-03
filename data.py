from database.ministatement import Ministatement
from datetime import datetime

# Mini statement function for Flask
def ministatement(account:int):
    try:
        ministatement_obj = Ministatement()
        transactions = ministatement_obj.get_ministatement(account_no=account)
        
        # If the returned value is a list of transactions, process timestamps and return it
        if isinstance(transactions, list):
            # Convert timestamp strings to datetime objects for template formatting
            processed_transactions = []
            for tx in transactions:
                # Convert timestamp string to datetime object
                try:
                    timestamp_str = tx[4]
                    timestamp_obj = datetime.strptime(timestamp_str, '%Y-%m-%d %H:%M:%S')
                    processed_tx = list(tx)
                    processed_tx[4] = timestamp_obj
                    processed_transactions.append(tuple(processed_tx))
                except (ValueError, IndexError):
                    # If timestamp parsing fails, keep as string
                    processed_transactions.append(tx)
            return processed_transactions
        else:
            # If something went wrong (e.g., account does not exist), return empty list
            return []
    except Exception as e:
        print(f"Error in ministatement function: {e}")
        return []
# Logout function for Flask
from flask import session, redirect
def logout_flask():
    session.clear()  # clear all session data
    return redirect("/login")
