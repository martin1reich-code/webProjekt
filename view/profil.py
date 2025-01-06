from flask import Flask, render_template,url_for,request,redirect,flash,session,Blueprint
from servis.profil import ProfileService
import auth
from servis.login import Login


profile=Blueprint('profile', __name__)

@profile.route("/", methods=['GET'])
def show_profile():
    user_id = session['ID']  # Získání ID uživatele ze session
    if not user_id:
        flash("Musíte být přihlášený.", "error")
        return redirect('/')

    user_details = ProfileService.get_user_details(user_id)
    if not user_details:
        flash("Nepodařilo se načíst detaily uživatele.", "error")
        return redirect("/")

    return render_template("profil/profile.html", user_details=user_details)

@profile.route("/update_password", methods=['POST'])
def update_password():
    user_id = session['ID']
    if not user_id:
        flash("Musíte být přihlášený.", "error")
        return redirect('/')

    current_password = request.form.get("current_password")
    new_password = request.form.get("new_password")
    confirm_password = request.form.get("confirm_password")

    if new_password != confirm_password:
        flash("Nové heslo a potvrzení se neshodují.", "error")
        return redirect(url_for("profile.show_profile"))

    success, message = ProfileService.update_password(user_id, current_password, new_password)

    if success:
        flash("Heslo bylo úspěšně změněno.", "success")
    else:
        flash(message, "error")

    return redirect(url_for("profile.show_profile"))