from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired, Length

class GameForm(FlaskForm):
    title = StringField('Titolo', validators=[DataRequired(), Length(max=200)])
    platform = StringField('Piattaforma', validators=[DataRequired(), Length(max=100)])
    status = StringField('Stato', validators=[DataRequired(), Length(max=50)])
    submit = SubmitField('Aggiungi')
