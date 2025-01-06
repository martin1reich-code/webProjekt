from database.database import get_db
from werkzeug.security import check_password_hash, generate_password_hash
from servis.login import Login
class ProfileService:
    @staticmethod
    def get_user_details(user_id):
        conn = get_db()
        try:
            user = conn.execute(
                'SELECT Name, Surname, Username, Email, Phone FROM User WHERE ID_user = ?',
                (user_id,)
            ).fetchone()
            return dict(user) if user else None
        except Exception as e:
            return None
        finally:
            conn.close()

    @staticmethod
    def update_password(user_id, current_password, new_password):
        try:
            conn = get_db()
            cursor = conn.cursor()

            hashed_current_password = Login.hash_password(current_password)
            cursor.execute(
                'SELECT Password FROM User WHERE ID_user = ?',
                (user_id,)
            )
            result = cursor.fetchone()

            if result:
                stored_password = result[0]
        
                if stored_password != hashed_current_password:
                    return False, "Současné heslo není správné."

            hashed_new_password = Login.hash_password(new_password)
            cursor.execute(
                'UPDATE User SET Password = ? WHERE ID_user = ?',
                (hashed_new_password, user_id)
            )
            conn.commit()
            return True, "Heslo bylo úspěšně změněno."
        except Exception as e:
            return False, "Nepodařilo se změnit heslo."
        finally:
            conn.close()
