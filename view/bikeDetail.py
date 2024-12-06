from datetime import datetime
from urllib import request
from flask import Flask, render_template,url_for,request,redirect,flash,session,Blueprint

from servis.bikeDetail_servis import BikeDetail
from servis.employe_servis import Employe

bikeDetail=Blueprint('bikeDetail', __name__)

@bikeDetail.route('/',methods=['GET', 'POST'])
def page(bike_id):

    bike = BikeDetail.get_bike_by_id(bike_id)

   #new_transaction_form = forms.NewTransactionForm(request.form, transaction_types, transaction_categories)
    # new_transaction_form=forms.RentalForm()
    if request.method == 'POST':
        od_date = datetime.strptime(request.form['od'], '%Y-%m-%d')
        do_date = datetime.strptime(request.form['do'], '%Y-%m-%d')
        current_date = datetime.now().date()
        try:
            user_id = session['ID']  # Bezpečný přístup ke klíči
        except KeyError:
            flash('Pro zapůjčení kola musíte být přihlašen', 'error')
            return redirect(url_for('bikeDetail.page', bike_id=bike_id))
        if request.form['od']>request.form['do']:
            flash('Špatné datum', 'error')
            return redirect(url_for('bikeDetail.page', bike_id=bike_id))

        if current_date>od_date.date():
            flash('Nemůžeš obědavat do minolosti', 'error')
            return redirect(url_for('bikeDetail.page', bike_id=bike_id))




        if (do_date - od_date).days > 6:
            flash('Kolo lze zapůjčit max na týden', 'error')
            return redirect(url_for('bikeDetail.page', bike_id=bike_id))


        if len(Employe.test_rentals(request.form['od'],request.form['do'])) == 0:

            BikeDetail.insert_transaction(
                    stratDate=request.form['od'],
                    endDate=request.form['do'],
                    PaymentMethod=request.form['options'],
                    Price=bike['Price'],
                    id_user=user_id,
                    id_bike=bike_id
                )
            flash('✅ Půjčka zarezervována', 'success')
            return redirect(url_for('bikeDetail.page', bike_id=bike_id))
        else:
            flash('Kolo je již v tomto datu zabrané', 'error')

    return render_template('bike/bikeDetail.html',bike=bike)