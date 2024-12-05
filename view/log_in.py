from flask import Flask, render_template,url_for,request,redirect,flash,session,Blueprint

from servis.login import Login

log_in=Blueprint('log_in', __name__)

@log_in.route("/", methods=['GET', 'POST'])
def page():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        return Login.process_login(username, password)

    return render_template('main/index.html')