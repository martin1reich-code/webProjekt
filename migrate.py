import sqlite3
import hashlib
from config import PASSWORD_SALT
from database.database import get_db
from app import app  

def migrate_passwords():
    """
    Funkce pro migraci hesel v databázi na hashovanou verzi.
    """
    
    with app.app_context():  
        conn = get_db()  
        cursor = conn.cursor()

        try:
            cursor.execute('SELECT Username, Password FROM User')
            users = cursor.fetchall()

            for username, plain_password in users:
                if len(plain_password) == 64:  
                    print(f"Heslo pro uživatele {username} je již hashováno. Přeskočeno.")
                    continue

                hashed_password = hashlib.sha256(f'{plain_password}{PASSWORD_SALT}'.encode()).hexdigest()

                cursor.execute(
                    'UPDATE User SET Password = ? WHERE Username = ?',
                    (hashed_password, username)
                )
                print(f"Heslo pro uživatele {username} bylo aktualizováno.")

            conn.commit()
            print("Migrace hesel dokončena.")
        except sqlite3.Error as e:
            print(f"Chyba při migraci hesel: {e}")
        finally:
            conn.close()  

if __name__ == '__main__':
    migrate_passwords()