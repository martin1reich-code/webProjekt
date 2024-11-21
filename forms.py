from flask_wtf import FlaskForm
from wtforms import Form, StringField, SelectField, validators
from wtforms.fields.choices import RadioField
from wtforms.fields.numeric import DecimalField
from wtforms.fields.simple import TextAreaField, SubmitField
from wtforms.validators import InputRequired, NumberRange, DataRequired


class NewTransactionForm(FlaskForm):
    def __init__(self, payment_options=None, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Nastavení možností platby dynamicky
        if payment_options:
            self.options.choices = payment_options

    # Pole pro datum "od"
    start_date = StringField(
        label='Od',
        validators=[DataRequired(message="Pole 'od' je povinné.")]
    )

    # Pole pro datum "do"
    end_date = StringField(
        label='Do',
        validators=[DataRequired(message="Pole 'do' je povinné.")]
    )

    # Výběr možností platby
    options = SelectField(
        label='Vyberte možnost platby',
        choices=[],  # Dynamicky přidáno při inicializaci
        validators=[DataRequired(message="Vyberte způsob platby.")]
    )

    # Tlačítko pro odeslání
    submit = SubmitField(label='Odeslat')