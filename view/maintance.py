from datetime import datetime
from urllib import request
from flask import Flask, render_template,url_for,request,redirect,flash,session,Blueprint

import auth

from servis.employe_servis import Employe

maintance=Blueprint('maintance', __name__)

@maintance.route("/", methods=['GET', 'POST'])
@auth.login_required
@auth.roles_required('employee')
def page(ID_servis):
    if request.method == 'POST':
        Employe.insert_maintance(
                                 Description=request.form['Komentař'],

                                 date=datetime.now().date(),
                                 ID_servis=ID_servis
                                    )
        Employe.update_servis_request_state(ID_servis)
        flash('✅ kontrola zadana', 'success')
        return redirect(url_for('history.history_page'))
    return render_template('servis_menu/maintenance.html',ID_servis=ID_servis)