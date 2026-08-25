from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()

# Points awarded for actions
POINTS = {
    'signup': 10,          # Signing up for an event
    'zone_cleared': 25,    # Marking a zone as cleared
    'event_completed': 15, # Bonus when event is marked completed (for attendees)
}


class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    role = db.Column(db.String(20), nullable=False, default='volunteer')  # 'volunteer' or 'organiser'
    points = db.Column(db.Integer, default=0, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    events_created = db.relationship('CleanupEvent', backref='organiser', lazy=True)
    signups = db.relationship('VolunteerSignup', backref='volunteer', lazy=True)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def is_organiser(self):
        return self.role == 'organiser'

    def add_points(self, amount):
        self.points = (self.points or 0) + amount

    def __repr__(self):
        return f'<User {self.username}>'


class CleanupEvent(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text, nullable=False)
    location = db.Column(db.String(200), nullable=False)
    event_date = db.Column(db.DateTime, nullable=False)
    waste_type = db.Column(db.String(100), default='General waste')
    max_volunteers = db.Column(db.Integer, default=20)
    status = db.Column(db.String(20), default='upcoming')  # upcoming, ongoing, completed, cancelled
    organiser_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    signups = db.relationship('VolunteerSignup', backref='event', lazy=True, cascade='all, delete-orphan')
    zones = db.relationship('Zone', backref='event', lazy=True, cascade='all, delete-orphan')

    @property
    def volunteer_count(self):
        return len(self.signups)

    @property
    def spots_left(self):
        return max(0, self.max_volunteers - self.volunteer_count)

    def __repr__(self):
        return f'<CleanupEvent {self.title}>'


class VolunteerSignup(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    event_id = db.Column(db.Integer, db.ForeignKey('cleanup_event.id'), nullable=False)
    signed_up_at = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(20), default='confirmed')  # confirmed, attended, no-show

    __table_args__ = (db.UniqueConstraint('user_id', 'event_id', name='unique_signup'),)

    def __repr__(self):
        return f'<Signup user={self.user_id} event={self.event_id}>'


class Zone(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.String(255))
    status = db.Column(db.String(20), default='pending')  # pending, in_progress, cleared
    event_id = db.Column(db.Integer, db.ForeignKey('cleanup_event.id'), nullable=False)
    cleared_by_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    cleared_at = db.Column(db.DateTime, nullable=True)
    notes = db.Column(db.Text)

    cleared_by = db.relationship('User', backref='zones_cleared')

    def __repr__(self):
        return f'<Zone {self.name} - {self.status}>'
