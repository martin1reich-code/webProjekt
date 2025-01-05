from database.database import get_db
from flask import flash
import hashlib
from config import PASSWORD_SALT
class Register:
    @staticmethod
    def register_customer(jmeno, prijmeni, login, email, cislo_telefonu, heslo):
        """Registrace zákazníka."""
        return Register._register_user(jmeno, prijmeni, login, email, cislo_telefonu, heslo, 'customer')

    @staticmethod
    def register_employee(jmeno, prijmeni, login, email, cislo_telefonu, heslo):
        """Registrace zaměstnance."""
        return Register._register_user(jmeno, prijmeni, login, email, cislo_telefonu, heslo, 'employee')

    @staticmethod
    def _register_user(jmeno, prijmeni, login, email, cislo_telefonu, heslo, role):
        """Obecná metoda pro registraci uživatele."""
        conn = get_db()
        try:
            hashed_password = hashlib.sha256(f'{heslo}{PASSWORD_SALT}'.encode()).hexdigest()
            conn.execute(
                'INSERT INTO User (Username, Password, Role, Name, Surname, Email, Phone) VALUES (?, ?, ?, ?, ?, ?, ?)',
                (login, hashed_password, role, jmeno, prijmeni, email, cislo_telefonu)
            )
            conn.commit()
            return True, f"{role.capitalize()} byl úspěšně vytvořen!"
        except Exception as e:
            return False, f"Chyba při registraci: {e}"
        finally:
            conn.close()
            
  
            
    