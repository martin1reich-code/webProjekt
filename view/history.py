from dominate.tags import form
from flask import Flask, render_template,url_for,request,redirect,flash,session,Blueprint

import auth
from servis.employe_servis import Employe

from servis.history import History

history=Blueprint('history', __name__)

@history.route("/", methods=['GET', 'POST'])
@auth.login_required
@auth.roles_required('employee')
def history_page():
    table = Employe.get_all()
    money_list=History.get_money()
    money = sum(row['Price'] for row in money_list)

    moust_rented_bike= History.most_rented_bike()

    moust_rented_bikes=History.most_rented_bikes()
    rented_bikes=History.rented_bikes()

    mounth=None

    if request.method == 'POST':

        mounth=Employe.get_rentals(request.form.get('month_from'),request.form.get('month_to'))

        return render_template('servis_menu/history.html',money=money,moust_rented_bike=moust_rented_bike,
                           moust_rented_bikes=moust_rented_bikes,rented_bikes=rented_bikes,mounth=mounth,table=table)

    return render_template('servis_menu/history.html',money=money,moust_rented_bike=moust_rented_bike,
                           moust_rented_bikes=moust_rented_bikes,rented_bikes=rented_bikes,mounth=mounth,table=table )