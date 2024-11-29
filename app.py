from xml.etree.ElementTree import tostring

from flask import Flask, render_template,url_for,request,redirect,flash,session
from flask_bootstrap import Bootstrap
import auth
import forms
from database import database
from database.database import get_db
from servis.bikeDetail_servis import BikeDetail
from servis.bike_servis import Bike
from servis.employe_servis import Employe
from datetime import datetime
import sqlite3

from servis.history import History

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

        try:
            conn = get_db()  
            cursor = conn.cursor()
            
            cursor.execute('SELECT Password, Username, Role FROM User WHERE Username = ? AND Password = ?', (username, password))
            result = cursor.fetchone()
            conn.close()

            if result:
                stored_password, user_id, Role = result

                if stored_password == password:
                    session['authenticated'] = 1
                    session['user_id'] = user_id
                    session['username'] = username
                    session['Role'] = Role
                    flash('Úspešně přihlášen', 'success')
                    return redirect('/')
                else:
                    error = 'Nesprávný login či heslo'
                    return render_template('index.html', login_error=error, show_login_modal=True)
            else:
                error = 'Nesprávný login či heslo'
                return render_template('index.html', login_error=error, show_login_modal=True)

        except sqlite3.Error as e:
            error = f"Database error: {e}"
            return render_template('index.html', login_error=error, show_login_modal=True)

    return render_template('index.html')

@app.route("/logout")
@auth.login_required
def logout():
    session.clear()
    flash('Odhlášen', 'success')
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
        
        username = login
        password = heslo
        role = 'customer'  
        name = jmeno
        surname = prijmeni

        conn = get_db() 
        try:
            conn.execute(
                'INSERT INTO User (Username, Password, Role, Name, Surname, Email, Phone) VALUES (?, ?, ?, ?, ?, ?, ?)',
                (username, password, role, name, surname, email, cislo_telefonu)
            )
            conn.commit()
            flash('Uživatel byl úspěšně vytvořen!', 'success')
        except sqlite3.Error as e:
            flash(f'Chyba při registraci: {e}', 'error')
        finally:
            conn.close()
        return redirect('/')
    return render_template('register.html')

    return render_template('register.html')
@app.route('/bikes')
def bikes():
    bikes=Bike.get_all()
    return render_template('bikes.html', bikes=bikes)




@app.route('/bikeDetail/<int:bike_id>',methods=['GET', 'POST'])
def bikeDetail_page(bike_id):

    bike = BikeDetail.get_bike_by_id(bike_id)

   #new_transaction_form = forms.NewTransactionForm(request.form, transaction_types, transaction_categories)
    # new_transaction_form=forms.RentalForm()
    if request.method == 'POST':
        try:
            user_id = session['user_id']  # Bezpečný přístup ke klíči
        except KeyError:
            flash('Pro zapůjčení kola musíte být přihlašen', 'error')
            return redirect(url_for('bikeDetail_page', bike_id=bike_id))

        BikeDetail.insert_transaction(
            stratDate=request.form['od'],
            endDate=request.form['do'],
            PaymentMethod=request.form['options'],
            Price=bike['Price'],
            id_user=user_id,
            id_bike=bike_id
        )

        flash('✅ Půjčka zarezervována', 'success')
        return redirect(url_for('bikeDetail_page', bike_id=bike_id))

    return render_template('bikeDetail.html',bike=bike)


@app.route("/profile", methods=['GET', 'POST'])
@auth.login_required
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
@auth.login_required
@auth.roles_required('employee')
def servis_page():
    if request.method == 'POST':
        Employe.insert_servi_reques(ProblemDescription=request.form['Popis'],
                                    RequestDate=datetime.now().date(),
                                    ID_bike=request.form['id_kola_pozadavek_servis'],
                                    )

        flash('✅ Požadavek na servis uspěšně odeslán', 'success')
        return redirect(url_for('servis_page'))
    table=Employe.get_all()


    return render_template('servis.html',table=table)
@app.route("/kontrola", methods=['GET', 'POST'])
@auth.login_required
@auth.roles_required('employee')
def maintance_page():
    if request.method == 'POST':
        Employe.insert_maintance(
                                 Description=request.form['Komentař'],
                                 State=request.form['options'],
                                 date=datetime.now().date(),
                                 ID_servis=request.form['id_pžadavku']
                                    )

        flash('✅ kontrola zadana', 'success')
        return redirect(url_for('maintance_page'))
    return render_template('maintenance.html')

@app.route("/history", methods=['GET', 'POST'])
@auth.login_required
@auth.roles_required('employee')
def history_page():
    money_list=History.get_money()
    money = sum(row['Price'] for row in money_list)

    moust_rented_bike= History.most_rented_bike()

    moust_rented_bikes=History.most_rented_bikes()

    return render_template('history.html',money=money,moust_rented_bike=moust_rented_bike,moust_rented_bikes=moust_rented_bikes )





if __name__ == '__main__':
    app.run(debug=True)