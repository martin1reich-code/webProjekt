from urllib import request
from flask import Flask, render_template,url_for,request,redirect,flash,session,Blueprint
from servis.register import Register

registration=Blueprint('registration', __name__)

@registration.route("/", methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        jmeno = request.form['jmeno']
        prijmeni = request.form['prijmeni']
        login = request.form['login']
        email = request.form['email']
        cislo_telefonu = request.form['cislo_telefonu']
        heslo = request.form['heslo']

        success, message = Register.register_user(jmeno, prijmeni, login, email, cislo_telefonu, heslo)

        if success:
            flash(message, 'success')
            return redirect('/')
        else:
            flash(message, 'error')

    return render_template('profil/register.html')