from flask import Flask, render_template, redirect, url_for, flash, request, abort, session, g
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from datetime import datetime
from models import db, User, CleanupEvent, VolunteerSignup, Zone, POINTS
from forms import RegistrationForm, LoginForm, EventForm, ZoneForm, ZoneStatusForm
from translations import t as translate
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'cleanstreets-dev-secret-change-in-production')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///cleanstreets.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'
login_manager.login_message_category = 'info'


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


# -------------------- Language & Date helpers --------------------

MONTHS_FR = {
    1: 'janv.', 2: 'févr.', 3: 'mars', 4: 'avr.', 5: 'mai', 6: 'juin',
    7: 'juil.', 8: 'août', 9: 'sept.', 10: 'oct.', 11: 'nov.', 12: 'déc.'
}
MONTHS_EN = {
    1: 'Jan', 2: 'Feb', 3: 'Mar', 4: 'Apr', 5: 'May', 6: 'Jun',
    7: 'Jul', 8: 'Aug', 9: 'Sep', 10: 'Oct', 11: 'Nov', 12: 'Dec'
}
DAYS_FR = {
    0: 'lun.', 1: 'mar.', 2: 'mer.', 3: 'jeu.', 4: 'ven.', 5: 'sam.', 6: 'dim.'
}
DAYS_EN = {
    0: 'Mon', 1: 'Tue', 2: 'Wed', 3: 'Thu', 4: 'Fri', 5: 'Sat', 6: 'Sun'
}

def format_date_helper(dt, include_day_name=False, include_time=False):
    if not dt:
        return ''
    lang = g.get('lang', 'en')
    day = dt.day
    year = dt.year
    month_name = MONTHS_FR.get(dt.month, '') if lang == 'fr' else MONTHS_EN.get(dt.month, '')
    
    parts = []
    if include_day_name:
        day_name = DAYS_FR.get(dt.weekday(), '') if lang == 'fr' else DAYS_EN.get(dt.weekday(), '')
        parts.append(f"{day_name}")
    parts.append(f"{day:02d} {month_name} {year}")
    date_str = " ".join(parts)
    if include_time:
        date_str += f" · {dt.strftime('%H:%M')}"
    return date_str


@app.template_filter('date_format')
def date_format_filter(dt):
    return format_date_helper(dt, include_day_name=False, include_time=False)


@app.template_filter('datetime_format')
def datetime_format_filter(dt):
    return format_date_helper(dt, include_day_name=False, include_time=True)


@app.template_filter('full_datetime_format')
def full_datetime_format_filter(dt):
    return format_date_helper(dt, include_day_name=True, include_time=True)


@app.template_filter('short_date_format')
def short_date_format_filter(dt):
    if not dt:
        return ''
    lang = g.get('lang', 'en')
    month_name = MONTHS_FR.get(dt.month, '') if lang == 'fr' else MONTHS_EN.get(dt.month, '')
    return f"{dt.day:02d} {month_name}"


@app.before_request
def set_language():
    lang = session.get('lang', 'en')
    if lang not in ('en', 'fr'):
        lang = 'en'
    g.lang = lang


@app.context_processor
def inject_i18n():
    def _(key):
        return translate(key, g.get('lang', 'en'))
    return {
        '_': _,
        'current_lang': g.get('lang', 'en'),
    }


@app.route('/set_language/<lang>')
def set_language_route(lang):
    if lang in ('en', 'fr'):
        session['lang'] = lang
    next_url = request.referrer or url_for('index')
    return redirect(next_url)


# -------------------- Routes --------------------

@app.route('/')
def index():
    upcoming = CleanupEvent.query.filter(
        CleanupEvent.status == 'upcoming',
        CleanupEvent.event_date >= datetime.utcnow()
    ).order_by(CleanupEvent.event_date.asc()).limit(6).all()
    return render_template('index.html', events=upcoming)


@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    form = RegistrationForm()
    if form.validate_on_submit():
        user = User(
            username=form.username.data,
            email=form.email.data.lower(),
            role=form.role.data
        )
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        flash(translate('Account created successfully! Please log in.', g.lang), 'success')
        return redirect(url_for('login'))
    return render_template('register.html', form=form)


@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data.lower()).first()
        if user and user.check_password(form.password.data):
            login_user(user)
            next_page = request.args.get('next')
            flash(f"{translate('Welcome back', g.lang)}, {user.username}!", 'success')
            return redirect(next_page or url_for('dashboard'))
        flash(translate('Invalid email or password.', g.lang), 'danger')
    return render_template('login.html', form=form)


@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash(translate('You have been logged out.', g.lang), 'info')
    return redirect(url_for('index'))


@app.route('/dashboard')
@login_required
def dashboard():
    if current_user.is_organiser():
        my_events = CleanupEvent.query.filter_by(organiser_id=current_user.id)\
            .order_by(CleanupEvent.event_date.desc()).all()
        return render_template('dashboard.html', events=my_events, role='organiser')
    else:
        my_signups = VolunteerSignup.query.filter_by(user_id=current_user.id)\
            .order_by(VolunteerSignup.signed_up_at.desc()).all()
        return render_template('dashboard.html', signups=my_signups, role='volunteer')


@app.route('/events')
def events():
    status_filter = request.args.get('status', 'upcoming')
    query = CleanupEvent.query
    if status_filter == 'upcoming':
        query = query.filter(CleanupEvent.status == 'upcoming',
                             CleanupEvent.event_date >= datetime.utcnow())
    elif status_filter == 'completed':
        query = query.filter(CleanupEvent.status == 'completed')
    events_list = query.order_by(CleanupEvent.event_date.asc()).all()
    return render_template('events.html', events=events_list, status_filter=status_filter)


@app.route('/event/create', methods=['GET', 'POST'])
@login_required
def create_event():
    if not current_user.is_organiser():
        flash(translate('Only organisers can create events.', g.lang), 'warning')
        return redirect(url_for('dashboard'))
    form = EventForm()
    if form.validate_on_submit():
        event = CleanupEvent(
            title=form.title.data,
            description=form.description.data,
            location=form.location.data,
            event_date=form.event_date.data,
            waste_type=form.waste_type.data,
            max_volunteers=form.max_volunteers.data,
            organiser_id=current_user.id
        )
        db.session.add(event)
        db.session.commit()
        flash(translate('Cleanup event created successfully!', g.lang), 'success')
        return redirect(url_for('event_detail', event_id=event.id))
    return render_template('create_event.html', form=form)


@app.route('/event/<int:event_id>')
def event_detail(event_id):
    event = CleanupEvent.query.get_or_404(event_id)
    already_signed = False
    if current_user.is_authenticated:
        already_signed = VolunteerSignup.query.filter_by(
            user_id=current_user.id, event_id=event.id
        ).first() is not None
    return render_template('event_detail.html', event=event, already_signed=already_signed)


@app.route('/event/<int:event_id>/signup', methods=['POST'])
@login_required
def signup_event(event_id):
    event = CleanupEvent.query.get_or_404(event_id)
    if event.status != 'upcoming':
        flash(translate('This event is no longer open for sign-ups.', g.lang), 'warning')
        return redirect(url_for('event_detail', event_id=event_id))
    if event.spots_left <= 0:
        flash(translate('Sorry, this event is full.', g.lang), 'warning')
        return redirect(url_for('event_detail', event_id=event_id))
    existing = VolunteerSignup.query.filter_by(user_id=current_user.id, event_id=event.id).first()
    if existing:
        flash(translate('You are already signed up for this event.', g.lang), 'info')
        return redirect(url_for('event_detail', event_id=event_id))
    signup = VolunteerSignup(user_id=current_user.id, event_id=event.id)
    db.session.add(signup)
    # Award points for signing up
    current_user.add_points(POINTS['signup'])
    db.session.commit()
    flash(f"{translate('You have successfully signed up!', g.lang)} (+{POINTS['signup']} {translate('pts', g.lang)})", 'success')
    return redirect(url_for('event_detail', event_id=event_id))


@app.route('/event/<int:event_id>/cancel_signup', methods=['POST'])
@login_required
def cancel_signup(event_id):
    signup = VolunteerSignup.query.filter_by(user_id=current_user.id, event_id=event_id).first()
    if signup:
        db.session.delete(signup)
        # Remove the signup points (simple approach)
        current_user.points = max(0, (current_user.points or 0) - POINTS['signup'])
        db.session.commit()
        flash(translate('Your signup has been cancelled.', g.lang), 'info')
    return redirect(url_for('event_detail', event_id=event_id))


@app.route('/event/<int:event_id>/zones', methods=['GET', 'POST'])
@login_required
def manage_zones(event_id):
    event = CleanupEvent.query.get_or_404(event_id)
    form = ZoneForm()
    if form.validate_on_submit() and event.organiser_id == current_user.id:
        zone = Zone(
            name=form.name.data,
            description=form.description.data,
            event_id=event.id
        )
        db.session.add(zone)
        db.session.commit()
        flash(translate('Zone added successfully.', g.lang), 'success')
        return redirect(url_for('manage_zones', event_id=event.id))
    return render_template('zones.html', event=event, form=form)


@app.route('/zone/<int:zone_id>/update', methods=['POST'])
@login_required
def update_zone(zone_id):
    zone = Zone.query.get_or_404(zone_id)
    event = zone.event
    # Organiser or any volunteer signed up can update
    can_update = (event.organiser_id == current_user.id) or \
                 VolunteerSignup.query.filter_by(user_id=current_user.id, event_id=event.id).first()
    if not can_update:
        abort(403)

    new_status = request.form.get('status')
    notes = request.form.get('notes', '')
    if new_status in ('pending', 'in_progress', 'cleared'):
        old_status = zone.status
        zone.status = new_status
        zone.notes = notes
        if new_status == 'cleared' and old_status != 'cleared':
            zone.cleared_by_id = current_user.id
            zone.cleared_at = datetime.utcnow()
            # Award points only once when first marked cleared
            current_user.add_points(POINTS['zone_cleared'])
        elif new_status != 'cleared':
            zone.cleared_by_id = None
            zone.cleared_at = None
        db.session.commit()
        pts_msg = f" (+{POINTS['zone_cleared']} {translate('pts', g.lang)})" if new_status == 'cleared' and old_status != 'cleared' else ""
        flash(f"{translate('Zone updated successfully.', g.lang)}{pts_msg}", 'success')
    return redirect(url_for('manage_zones', event_id=event.id))


@app.route('/event/<int:event_id>/complete', methods=['POST'])
@login_required
def complete_event(event_id):
    event = CleanupEvent.query.get_or_404(event_id)
    if event.organiser_id != current_user.id:
        abort(403)
    event.status = 'completed'
    # Bonus points for all volunteers who signed up
    for signup in event.signups:
        volunteer = signup.volunteer
        volunteer.add_points(POINTS['event_completed'])
    db.session.commit()
    flash(f"{translate('Event marked as completed. Volunteers earned bonus points!', g.lang)} (+{POINTS['event_completed']} {translate('pts', g.lang)})", 'success')
    return redirect(url_for('event_detail', event_id=event.id))


@app.route('/leaderboard')
def leaderboard():
    # Top volunteers by points (exclude organisers who have 0 activity or show everyone with points)
    top_users = User.query.filter(User.points > 0)\
        .order_by(User.points.desc(), User.username.asc())\
        .limit(50).all()
    return render_template('leaderboard.html', top_users=top_users, points_table=POINTS)


# -------------------- CLI / Init --------------------

@app.cli.command('init-db')
def init_db():
    """Initialize the database and create tables."""
    db.create_all()
    print('Database initialized.')


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, host='0.0.0.0', port=5000)
