from app.forms import LoginForm, SignupForm, MoodForm
import pytest

@pytest.fixture
def login_form():
    return LoginForm()

@pytest.fixture
def signup_form():
    return SignupForm()

@pytest.fixture
def mood_form():
    return MoodForm()

def test_login_form_validation(login_form):
    login_form.username.data = "testuser"
    login_form.password.data = "password123"
    assert login_form.validate() is True

def test_signup_form_validation(signup_form):
    signup_form.username.data = "newuser"
    signup_form.password.data = "newpassword123"
    signup_form.email.data = "newuser@example.com"
    assert signup_form.validate() is True

def test_mood_form_validation(mood_form):
    mood_form.mood.data = "happy"
    assert mood_form.validate() is True

def test_login_form_invalid_username(login_form):
    login_form.username.data = ""
    login_form.password.data = "password123"
    assert login_form.validate() is False

def test_signup_form_invalid_email(signup_form):
    signup_form.username.data = "newuser"
    signup_form.password.data = "newpassword123"
    signup_form.email.data = "invalid-email"
    assert signup_form.validate() is False

def test_mood_form_invalid_mood(mood_form):
    mood_form.mood.data = ""
    assert mood_form.validate() is False