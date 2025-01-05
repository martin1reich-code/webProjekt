from urllib import request
from flask import Flask, render_template,url_for,request,redirect,flash,session,Blueprint
from servis.register import Register
from database.database import get_db
from functools import wraps

registration=Blueprint('registration', __name__)

def employee_required(f):
    """Dekorátor pro kontrolu, že uživatel je zaměstnanec."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'username' not in session:
            flash("Musíte být přihlášený.", 'error')
            return redirect('/')
        if session['Role'] != 'employee':
            flash("Tato akce je dostupná pouze pro zaměstnance.", 'error')
            return redirect('/')
        return f(*args, **kwargs)
    return decorated_function

@registration.route("/register", methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        jmeno = request.form['jmeno']
        prijmeni = request.form['prijmeni']
        login = request.form['login']
        email = request.form['email']
        cislo_telefonu = request.form['cislo_telefonu']
        heslo = request.form['heslo']
        success, message = Register.register_customer(jmeno, prijmeni, login, email, cislo_telefonu, heslo)

        if success:
            flash(message, 'success')
            return redirect('/')
        else:
            flash(message, 'error')

    return render_template('profil/register.html')

@registration.route("/register_employee", methods=['GET', 'POST'])
@employee_required
def register_employee():
    if request.method == 'POST':
        jmeno = request.form['jmeno']
        prijmeni = request.form['prijmeni']
        login = request.form['login']
        email = request.form['email']
        cislo_telefonu = request.form['cislo_telefonu']
        heslo = request.form['heslo']
        role = request.form['role']

        if role == 'employee':
            success, message = Register.register_employee(jmeno, prijmeni, login, email, cislo_telefonu, heslo)
        else:
            success, message = Register.register_customer(jmeno, prijmeni, login, email, cislo_telefonu, heslo)

        if success:
            flash(message, 'success')
            return redirect('/') 
        else:
            flash(message, 'error')

    return render_template('profil/register_employee.html')