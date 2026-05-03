# Full Stack ATM Application

A Flask-based ATM application with SQLite database for managing bank accounts, transactions, and user operations.

## Features

- User registration and login
- Balance inquiry
- Deposit and withdrawal
- Fund transfer between accounts
- Mini statement (last 10 transactions)

### Mini Statement

The mini statement feature displays the last 10 transactions for a user, including:
- Transaction ID
- Account Number
- Transaction Type (Deposit, Withdrawal, Transfer)
- Amount
- Date & Time

Transactions are displayed in reverse chronological order (newest first).

### Registration Rules

- Account numbers must be unique
- Email addresses must be unique
- Both account number and email are validated before registration
- Initial deposit amount is required during registration
- **After successful registration, users are automatically redirected to the login page**

## Deployment on PythonAnywhere

### Prerequisites
- PythonAnywhere account
- Basic knowledge of PythonAnywhere web apps

### Steps to Deploy

1. **Upload your project files** to PythonAnywhere using the Files tab or Git.

2. **Create a virtual environment** (optional but recommended):
   ```
   python -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```
   pip install -r requirements.txt
   ```

4. **Set up the web app**:
   - Go to the Web tab in PythonAnywhere
   - Create a new web app
   - Choose Flask as the framework
   - Set the Python version (3.8 or higher recommended)
   - Set the source code path to your project directory
   - Set the WSGI configuration file path

5. **Configure WSGI file**:
   Create/edit the WSGI file (usually `/var/www/yourusername_pythonanywhere_com_wsgi.py`):
   ```python
   import sys
   import os

   # Add your project directory to the sys.path
   project_home = '/home/yourusername/your_project_directory'
   if project_home not in sys.path:
       sys.path.insert(0, project_home)

   # Import your Flask app
   from app import app as application
   ```

6. **Database setup**:
   - The SQLite database file `bank.db` will be created automatically when you first run the app
   - Make sure the database file has write permissions

7. **Reload the web app**:
   - Go back to the Web tab and click "Reload"

## Database

The application uses SQLite with the following tables:
- `ACCOUNTS`: Stores account numbers and passwords
- `USERS`: Stores user details and balances
- `TRANSACTIONS`: Stores transaction history

### Thread Safety

The application implements thread-safe database connections using Python's `threading.local()` to ensure proper SQLite usage in Flask's multi-threaded environment. Each thread gets its own database connection and cursor, preventing SQLite's "database locked" errors in production.

### Security Notes

- Change the `app.secret_key` in `app.py` to a secure random key
- In production, implement proper password hashing
- Consider adding input validation and sanitization

### Usage

Once deployed, users can:
- Register new accounts
- Login with account number and password
- Check balance
- Deposit money
- Withdraw money
- Transfer funds to other accounts
- View mini statement