from database.database import get_db
from flask import flash
import hashlib
from config import PASSWORD_SALT
class Register:
    @staticmethod
    def register_user(jmeno, prijmeni, login, email, cislo_telefonu, heslo):
        """
        Vloží uživatele do databáze.
        """
        conn = get_db()
        try:
            hashed_password = hashlib.sha256(f'{heslo}{PASSWORD_SALT}'.encode()).hexdigest()

            conn.execute(
                'INSERT INTO User (Username, Password, Role, Name, Surname, Email, Phone) VALUES (?, ?, ?, ?, ?, ?, ?)',
                (login, hashed_password, 'customer', jmeno, prijmeni, email, cislo_telefonu)
            )
            conn.commit()
            return True, "Uživatel byl úspěšně vytvořen!"
        except Exception as e:
            return False, f"Chyba při registraci: {e}"
        finally:
            conn.close()