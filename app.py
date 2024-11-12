from flask import Flask, render_template,url_for,request,redirect
from flask_bootstrap import Bootstrap
app = Flask(__name__)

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

    return render_template('bikeState')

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

if __name__ == '__main__':
    app.run(debug=True)