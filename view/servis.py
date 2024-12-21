from datetime import datetime
from urllib import request
from flask import Flask, render_template,url_for,request,redirect,flash,session,Blueprint

import auth

from servis.employe_servis import Employe
from servis.history import History

servis=Blueprint('servis', __name__)

@servis.route("/", methods=['GET', 'POST'])
@auth.login_required
@auth.roles_required('employee')
def page(bike_id, ID_rental):
    if request.method == 'POST':
        Employe.insert_servi_reques(ProblemDescription=request.form['Popis'],
                                    RequestDate=datetime.now().date(),
                                    ID_bike=bike_id,
                                    )

        flash('✅ Požadavek na servis uspěšně odeslán', 'success')

        Employe.update_rental_status_to_completed(ID_rental)



        return redirect(url_for('history.history_page'))

    table=Employe.get_all()
    rented_bikes=History.rented_bikes()



    return render_template('servis_menu/servis.html',table=table)