from urllib import request
from flask import Flask, render_template,url_for,request,redirect,flash,session,Blueprint

import auth
from servis.bikeDetail_servis import BikeDetail
from servis.employe_servis import Employe

addBike=Blueprint('addBike', __name__)

@addBike.route("/", methods=['GET', 'POST'])
@auth.login_required
@auth.roles_required('employee')
def page():
    if request.method == 'POST':
        try:
            Image = request.form['image']
        except KeyError:
            Image='images/otaznik.png'


            Employe.insert_New_bike(Name=request.form['name'],
                                    Year=request.form['year'],
                                    Description=request.form['description'],
                                    Status=request.form['status'],
                                    Image=Image,
                                    Price=request.form['price'])

        flash('✅ Kolo přidáno', 'success')
        return redirect(url_for('addBike.page'))
    return render_template('bike/addBike.html')