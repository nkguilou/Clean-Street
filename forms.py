from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, TextAreaField, SelectField, IntegerField, DateTimeLocalField
from wtforms.validators import DataRequired, EqualTo, Length, ValidationError, Optional, NumberRange, Regexp
from flask import g
from models import User
from translations import t as translate

EMAIL_REGEX = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'


class RegistrationForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired(), Length(min=3, max=80)])
    email = StringField('Email', validators=[DataRequired(), Regexp(EMAIL_REGEX, message='Invalid email address.')])
    password = PasswordField('Password', validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField('Confirm Password', validators=[DataRequired(), EqualTo('password')])
    role = SelectField('I want to join as', choices=[
        ('volunteer', 'Volunteer'),
        ('organiser', 'Organiser')
    ], validators=[DataRequired()])
    submit = SubmitField('Register')

    def validate_username(self, username):
        user = User.query.filter_by(username=username.data).first()
        if user:
            raise ValidationError(translate('Username already taken. Please choose another.', g.get('lang', 'en')))

    def validate_email(self, email):
        user = User.query.filter_by(email=email.data).first()
        if user:
            raise ValidationError(translate('Email already registered.', g.get('lang', 'en')))


class LoginForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Regexp(EMAIL_REGEX, message='Invalid email address.')])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Login')


class EventForm(FlaskForm):
    title = StringField('Event Title', validators=[DataRequired(), Length(max=150)])
    description = TextAreaField('Description', validators=[DataRequired(), Length(min=20)])
    location = StringField('Location / Meeting Point', validators=[DataRequired(), Length(max=200)])
    event_date = DateTimeLocalField('Date & Time', format='%Y-%m-%dT%H:%M', validators=[DataRequired()])
    waste_type = SelectField('Primary Waste Type', choices=[
        ('General waste', 'General waste'),
        ('Plastic', 'Plastic'),
        ('Organic / Green waste', 'Organic / Green waste'),
        ('Electronic waste', 'Electronic waste'),
        ('Mixed / Hazardous', 'Mixed / Hazardous'),
        ('Other', 'Other')
    ], validators=[DataRequired()])
    max_volunteers = IntegerField('Max Volunteers', validators=[DataRequired(), NumberRange(min=1, max=500)], default=20)
    submit = SubmitField('Create Event')


class ZoneForm(FlaskForm):
    name = StringField('Zone Name', validators=[DataRequired(), Length(max=100)])
    description = StringField('Short Description', validators=[Optional(), Length(max=255)])
    submit = SubmitField('Add Zone')


class ZoneStatusForm(FlaskForm):
    status = SelectField('Status', choices=[
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('cleared', 'Cleared')
    ], validators=[DataRequired()])
    notes = TextAreaField('Notes (optional)', validators=[Optional()])
    submit = SubmitField('Update Status')
