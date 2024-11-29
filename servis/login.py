from flask import session, flash, render_template, redirect
from database.database import get_db
import sqlite3


class Login:
    @staticmethod
    def process_login(username, password):
        """
        Logika zpracování přihlášení.
        """
        try:
            conn = get_db()  
            cursor = conn.cursor()

            cursor.execute(
                'SELECT Password, Username, Role FROM User WHERE Username = ? AND Password = ?',
                (username, password)
            )
            result = cursor.fetchone()
            conn.close()

            if result:
                stored_password, user_id, role = result

                if stored_password == password:
                    session['authenticated'] = 1
                    session['user_id'] = user_id
                    session['username'] = username
                    session['Role'] = role
                    flash('Úspešně přihlášen', 'success')
                    return redirect('/')
                else:
                    error = 'Nesprávný login či heslo'
                    return render_template('index.html', login_error=error, show_login_modal=True)
            else:
                error = 'Nesprávný login či heslo'
                return render_template('index.html', login_error=error, show_login_modal=True)

        except sqlite3.Error as e:
            error = f"Chyba databáze: {e}"
            return render_template('index.html', login_error=error, show_login_modal=True)