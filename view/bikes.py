from flask import Flask, render_template,url_for,request,redirect,flash,session,Blueprint

from servis.bike_servis import Bike

bikes=Blueprint('bikes', __name__)

@bikes.route('/')
def page():
    bikes=Bike.get_all()
    return render_template('bike/bikes.html', bikes=bikes)