"""Database utilities for handling I/O errors and connection issues"""

from flask import current_app
from sqlalchemy import event
from sqlalchemy.pool import Pool
import sqlite3
import logging

logger = logging.getLogger(__name__)

def setup_database_handlers(app):
    """Setup database connection handlers and error recovery"""
    
    # Ensure instance folder exists
    import os
    instance_path = os.path.join(app.instance_path)
    os.makedirs(instance_path, exist_ok=True)
    
    @event.listens_for(Pool, "connect")
    def set_sqlite_pragma(dbapi_connection, connection_record):
        """Configure SQLite for better concurrency"""
        if isinstance(dbapi_connection, sqlite3.Connection):
            cursor = dbapi_connection.cursor()
            try:
                # Enable WAL mode (Write-Ahead Logging) for better concurrency
                cursor.execute('PRAGMA journal_mode=WAL')
                # Set busy timeout (in milliseconds)
                cursor.execute('PRAGMA busy_timeout=15000')  # 15 seconds
                # Enable synchronous mode for better performance with WAL
                cursor.execute('PRAGMA synchronous=NORMAL')
                cursor.close()
            except Exception as e:
                logger.warning(f"Could not set SQLite pragmas: {e}")
                try:
                    cursor.close()
                except:
                    pass
    
    @event.listens_for(Pool, "checkout")
    def receive_checkout(dbapi_conn, connection_record, connection_proxy):
        """Verify connection is alive before using"""
        try:
            # Test the connection with a simple query
            cursor = dbapi_conn.cursor()
            cursor.execute("SELECT 1")
            cursor.close()
        except Exception as e:
            # If connection is bad, raise DisconnectionError to get a new one
            from sqlalchemy import exc
            raise exc.DisconnectionError() from e

def retry_on_io_error(max_retries=3):
    """Decorator to retry database operations on I/O errors"""
    from functools import wraps
    from sqlalchemy.exc import OperationalError
    import time
    
    def decorator(f):
        @wraps(f)
        def wrapper(*args, **kwargs):
            retries = 0
            while retries < max_retries:
                try:
                    return f(*args, **kwargs)
                except OperationalError as e:
                    if 'I/O error' in str(e) or 'disk I/O error' in str(e):
                        retries += 1
                        if retries < max_retries:
                            wait_time = 0.5 * (2 ** retries)  # Exponential backoff
                            logger.warning(f"Database I/O error, retry {retries}/{max_retries} after {wait_time}s: {e}")
                            time.sleep(wait_time)
                        else:
                            logger.error(f"Database I/O error after {max_retries} retries: {e}")
                            raise
                    else:
                        raise
            return f(*args, **kwargs)
        return wrapper
    return decorator

def init_db_utils(app):
    """Initialize database utilities"""
    setup_database_handlers(app)
