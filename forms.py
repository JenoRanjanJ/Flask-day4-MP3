from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Length, Optional, Email

class FeedbackForm(FlaskForm):
    name = StringField("Name", validators=[Length(max=80)])
    email = StringField("Email", validators=[Optional(), Email()])
    message = TextAreaField("Message", validators=[DataRequired(), Length(min=10, max=1000)])
    submit = SubmitField("Send Feedback")
