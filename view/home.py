from flask import Blueprint, render_template

from servis.bike_servis import Bike

home=Blueprint('home', __name__)

@home.route("/")
def page():
    bikes = Bike.get_all()
    return render_template('main/index.html', bikes=bikes)