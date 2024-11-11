from flask import Flask, render_template,url_for,request,redirect
from flask_bootstrap import Bootstrap
app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/bikestate')
def bikeState():
    return render_template('bikestate.html')

if __name__ == '__main__':
    app.run(debug=True)