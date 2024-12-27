from urllib import request

from flask import Flask
from database import database

from view.addBike import addBike
from view.bikeDetail import bikeDetail
from view.bikes import bikes
from view.end import end
from view.history import history
from view.home import home
from view.log_in import log_in
from view.logout import logout
from view.maintance import maintance
from view.profil import profile
from view.register import registration
from view.servis import servis

app = Flask(__name__)
app.config['DEBUG'] = True
app.config.from_object('config')
database.init_app(app)

app.register_blueprint(home, url_prefix='/')
app.register_blueprint(registration, url_prefix='/register')
app.register_blueprint(log_in, url_prefix='/login')
app.register_blueprint(profile, url_prefix='/profile')
app.register_blueprint(logout, url_prefix='/logout')
app.register_blueprint(bikes, url_prefix='/bikes')
app.register_blueprint(bikeDetail, url_prefix='/bikeDetail/<int:bike_id>')
app.register_blueprint(servis, url_prefix='/servise/<int:bike_id>,<int:ID_rental>')
app.register_blueprint(maintance, url_prefix='/maintanence/<int:ID_servis>')
app.register_blueprint(history, url_prefix='/history')
app.register_blueprint(addBike, url_prefix='/addBike')
app.register_blueprint(end, url_prefix='/end/<int:ID_rental>')




if __name__ == '__main__':
    app.run(debug=True)