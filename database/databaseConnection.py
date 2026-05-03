import sqlite3
import os
import threading

# Get the directory of the current file
db_dir = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(os.path.dirname(db_dir), 'bank.db')

# Thread-local storage for database connections
local = threading.local()

def get_connection():
    """Get a thread-local database connection"""
    if not hasattr(local, 'connection'):
        local.connection = sqlite3.connect(db_path, check_same_thread=False)
        # Enable foreign key constraints
        local.connection.execute("PRAGMA foreign_keys = ON")
    return local.connection

def get_cursor():
    """Get a thread-local cursor"""
    if not hasattr(local, 'cursor'):
        local.cursor = get_connection().cursor()
    return local.cursor

def close_connection():
    """Close the thread-local connection"""
    if hasattr(local, 'connection'):
        local.connection.close()
        delattr(local, 'connection')
    if hasattr(local, 'cursor'):
        delattr(local, 'cursor')

# For backward compatibility, provide these as functions
def get_database_config():
    return get_connection()

def get_database_cursor():
    return get_cursor()

# Keep these for backward compatibility but they will create new connections
database_config = None
cursor = None