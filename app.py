from flask import Flask, render_template,url_for,request,redirect
from flask_bootstrap import Bootstrap
from database import database
app = Flask(__name__)
app.config['DEBUG'] = True
app.config.from_object('config')
database.init_app(app)

@app.route("/")
def home():
    return render_template('index.html')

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
    return render_template('bikes.html')

@app.route('/bikeDetail')
def bikeDetail():
    return render_template('bikeDetail.html')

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
if __name__ == '__main__':
    app.run(debug=True)