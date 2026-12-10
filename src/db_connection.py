from contextlib import contextmanager
from pathlib import Path
import sqlite3

DATA_DIR = Path(__file__).parent.parent.resolve() / 'data'

@contextmanager
def db_connection(database, path = DATA_DIR):
    print(f'Connecting to database {database}')

    try:
        conn = sqlite3.connect(path / database)
        cursor = conn.cursor()
        yield cursor
        conn.commit()
    except Exception as e:
        conn.rollback()
        raise e
    finally:
        cursor.close()
        conn.close()
        print(f'Disconnect from database...')