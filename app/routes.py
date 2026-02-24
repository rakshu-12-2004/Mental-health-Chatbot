from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from app.forms import LoginForm, SignupForm, MoodForm
from app.models import User, MoodHistory
import pandas as pd

app = Blueprint('app', __name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and user.check_password(form.password.data):
            session['user_id'] = user.id
            flash('Login successful!', 'success')
            return redirect(url_for('app.dashboard'))
        flash('Invalid email or password', 'danger')
    return render_template('login.html', form=form)

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    form = SignupForm()
    if form.validate_on_submit():
        new_user = User(email=form.email.data, password=form.password.data)
        new_user.save()
        flash('Signup successful! Please log in.', 'success')
        return redirect(url_for('app.login'))
    return render_template('signup.html', form=form)

@app.route('/dashboard')
def dashboard():
    user_id = session.get('user_id')
    if not user_id:
        return redirect(url_for('app.login'))
    user_data = MoodHistory.query.filter_by(user_id=user_id).all()
    return render_template('dashboard.html', user_data=user_data)

@app.route('/chatbot', methods=['GET', 'POST'])
def chatbot():
    form = MoodForm()
    if form.validate_on_submit():
        mood_data = form.mood.data
        # Process mood data with NLP and save to CSV
        # Example: save_mood_data_to_csv(user_id, mood_data)
        flash('Mood recorded successfully!', 'success')
    return render_template('chatbot.html', form=form)