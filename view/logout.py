from flask import Flask, render_template,url_for,request,redirect,flash,session,Blueprint

import auth
from servis.login import Login

logout=Blueprint('logout', __name__)
@logout.route("/")
@auth.login_required
def page():
    session.clear()
    flash('Odhlášen', 'success')
    return redirect('/')
