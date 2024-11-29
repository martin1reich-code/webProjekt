from flask_wtf import FlaskForm
from wtforms import Form, StringField, SelectField, validators
from wtforms.fields.choices import RadioField
from wtforms.fields.datetime import DateField
from wtforms.fields.numeric import DecimalField, IntegerField
from wtforms.fields.simple import TextAreaField, SubmitField
from wtforms.validators import InputRequired, NumberRange, DataRequired


class RentalForm(FlaskForm):
    start_date = DateField('Start Date', format='%Y-%m-%d', validators=[DataRequired()])
    end_date = DateField('End Date', format='%Y-%m-%d', validators=[DataRequired()])
    payment_method = SelectField('Payment Method', choices=[('Cash', 'Cash'), ('Card', 'Card')], validators=[DataRequired()])
    price = DecimalField('Price', places=2, validators=[DataRequired()])
    bike_id = IntegerField('Bike ID', validators=[DataRequired()])
    user_id = IntegerField('User ID', validators=[DataRequired()])