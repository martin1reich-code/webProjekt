from xml.etree.ElementTree import tostring

from flask import Flask, render_template,url_for,request,redirect,flash
from flask_bootstrap import Bootstrap
from database import database
from database.database import get_db
from servis.bikeDetail_servis import BikeDetail
from servis.bike_servis import Bike
from servis.employe_servis import Employe
from datetime import datetime

app = Flask(__name__)
app.config['DEBUG'] = True
app.config.from_object('config')
database.init_app(app)

@app.route("/")
def home():
    bikes = Bike.get_all()
    return render_template('index.html', bikes=bikes)

@app.route("/bikestate")
def bikeState():
    return render_template('bikestate.html')

@app.route("/login", methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        return redirect('/')

@app.route("/register" ,methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        jmeno = request.form['jmeno']
        prijmeni = request.form['prijmeni']
        login = request.form['login']
        email = request.form['email']
        cislo_telefonu = request.form['cislo_telefonu']
        heslo = request.form['heslo']
        return redirect('/')

    return render_template('register.html')
@app.route('/bikes')
def bikes():
    bikes=Bike.get_all()
    return render_template('bikes.html', bikes=bikes)




@app.route('/bikeDetail/<int:bike_id>',methods=['GET', 'POST'])
def bikeDetail_page(bike_id):

    bike = BikeDetail.get_bike_by_id(bike_id)

   #new_transaction_form = forms.NewTransactionForm(request.form, transaction_types, transaction_categories)

    if request.method == 'POST':
        BikeDetail.insert_transaction(stratDate=request.form['od'],
                                      endDate=request.form['do'],
                                      PaymentMethod=request.form['options'],
                                      Price=bike['Price'],
                                      id_user=1,
                                      id_bike=bike_id
                                      )

        flash('✅ Půjčka zarezervována', 'success')
        return redirect(url_for('bikeDetail_page', bike_id=bike_id))

    return render_template('bikeDetail.html',bike=bike)


@app.route("/profile", methods=['GET', 'POST'])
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
    return render_template('profile.html')

@app.route("/servis", methods=['GET', 'POST'])
def servis_page():
    if request.method == 'POST':
        Employe.insert_servi_reques(ProblemDescription=request.form['Popis'],
                                    RequestDate=datetime.now(),
                                    ID_bike=request.form['id_kola_pozadavek_servis'],
                                    )

        flash('✅ Požadavek na servis uspěšně odeslán', 'success')
        return redirect(url_for('servis_page'))



    return render_template('servis.html')
@app.route("/kontrola", methods=['GET', 'POST'])
def maintance_page():
    if request.method == 'POST':
        Employe.insert_maintance(
                                 Description=request.form['Komentař'],
                                 State=request.form['options'],
                                 date=datetime.now(),
                                 ID_servis=request.form['id_pžadavku']
                                    )

        flash('✅ kontrola zadana', 'success')
        return redirect(url_for('maintance_page'))
    return render_template('maintenance.html')

@app.route("/history", methods=['GET', 'POST'])
def history_page():

    return render_template('history.html')
if __name__ == '__main__':
    app.run(debug=True)