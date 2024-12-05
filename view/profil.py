from flask import Flask, render_template,url_for,request,redirect,flash,session,Blueprint

import auth
from servis.login import Login

profile=Blueprint('profile', __name__)

@profile.route("/", methods=['GET', 'POST'])
@auth.login_required
def update_profile():
    if request.method == 'POST':
        new_jmeno = request.form.get('jmeno')
        new_prijmeni = request.form.get('prijmeni')
        new_login = request.form.get('login')
        new_cislo_telefonu = request.form.get('cislo_telefonu')
        new_email = request.form.get('email')
        new_password = request.form.get('password')
        return render_template(
            'profile.html',
            jmeno=new_jmeno,
            prijmeni=new_prijmeni,
            login=new_login,
            cislo_telefonu=new_cislo_telefonu,
            email=new_email,
            password=new_password
        )
    return render_template('profil/profile.html')