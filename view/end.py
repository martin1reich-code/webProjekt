from flask import Flask, render_template,url_for,request,redirect,flash,session,Blueprint

from servis.bike_servis import Bike
from servis.employe_servis import Employe

end=Blueprint('end', __name__)

@end.route('/')
def page(ID_rental):
    Employe.update_rental_status_to_completed(ID_rental)

    return redirect(url_for('history.history_page'))