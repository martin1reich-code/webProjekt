from datetime import datetime
from urllib import request
from flask import Flask, render_template,url_for,request,redirect,flash,session,Blueprint

import auth

from servis.employe_servis import Employe

servis=Blueprint('servis', __name__)

@servis.route("/", methods=['GET', 'POST'])
@auth.login_required
@auth.roles_required('employee')
def page():
    if request.method == 'POST':
        Employe.insert_servi_reques(ProblemDescription=request.form['Popis'],
                                    RequestDate=datetime.now().date(),
                                    ID_bike=request.form['id_kola_pozadavek_servis'],
                                    )

        flash('✅ Požadavek na servis uspěšně odeslán', 'success')
        return redirect(url_for('servis.page'))

    table=Employe.get_all()



    return render_template('servis_menu/servis.html',table=table)