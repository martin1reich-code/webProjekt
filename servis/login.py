from flask import session, flash, render_template, redirect
from database.database import get_db
import sqlite3
import hashlib
from config import PASSWORD_SALT

class Login:
    
    @staticmethod
    def hash_password(password):
        return hashlib.sha256(f'{password}{PASSWORD_SALT}'.encode()).hexdigest()
    
    @staticmethod
    def process_login(username, password):
        """
        Logika zpracování přihlášení.
        """
        try:
            conn = get_db()  
            cursor = conn.cursor()
            hashed_password = Login.hash_password(password)
            cursor.execute(
                'SELECT Password, Username, Role, ID_user FROM User WHERE Username = ?',
                (username,)
            )
            result = cursor.fetchone()
            conn.close()

            if result:
                stored_password, user_id, role,ID_user = result

                if stored_password == hashed_password:
                    session['authenticated'] = 1
                    session['user_id'] = user_id
                    session['username'] = username
                    session['Role'] = role
                    session['ID']= ID_user
                    flash('Úspešně přihlášen', 'success')
                    return redirect('/')
                else:
                    error = 'Nesprávný login či heslo'
                    return render_template('main/index.html', login_error=error, show_login_modal=True)
            else:
                error = 'Nesprávný login či heslo'
                return render_template('main/index.html', login_error=error, show_login_modal=True)

        except sqlite3.Error as e:
            error = f"Chyba databáze: {e}"
            return render_template('main/index.html', login_error=error, show_login_modal=True)