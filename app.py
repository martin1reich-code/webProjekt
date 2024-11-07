from flask import Flask, render_template,url_for,request,redirect

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/bikestate')
def bikeState():
    return render_template('bikestate.html')
@app.route('/bikes')
def bikes():
    return render_template('bikes.html')

@app.route('/bikeDetail')
def bikeDetail():
    return render_template('bikeDetail.html')
if __name__ == '__main__':
    app.run(debug=True)