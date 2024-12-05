from urllib import request
from flask import Flask, render_template,url_for,request,redirect,flash,session,Blueprint

from servis.bikeDetail_servis import BikeDetail

bikeDetail=Blueprint('bikeDetail', __name__)

@bikeDetail.route('/',methods=['GET', 'POST'])
def page(bike_id):

    bike = BikeDetail.get_bike_by_id(bike_id)

   #new_transaction_form = forms.NewTransactionForm(request.form, transaction_types, transaction_categories)
    # new_transaction_form=forms.RentalForm()
    if request.method == 'POST':
        try:
            user_id = session['ID']  # Bezpečný přístup ke klíči
        except KeyError:
            flash('Pro zapůjčení kola musíte být přihlašen', 'error')
            return redirect(url_for('bikeDetail.page', bike_id=bike_id))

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

    return render_template('bike/bikeDetail.html',bike=bike)