from app import app
import pytest

@pytest.fixture
def client():
    with app.test_client() as client:
        yield client

def test_index(client):
    response = client.get('/')
    assert response.status_code == 200
    assert b'Welcome to the Mental Health Chatbot' in response.data

def test_login(client):
    response = client.get('/login')
    assert response.status_code == 200
    assert b'Login' in response.data

def test_dashboard(client):
    response = client.get('/dashboard')
    assert response.status_code == 302  # Redirect if not logged in
    # Add more tests for logged-in users

def test_chatbot(client):
    response = client.get('/chatbot')
    assert response.status_code == 200
    assert b'Chatbot Interface' in response.data

def test_signup(client):
    response = client.get('/signup')
    assert response.status_code == 200
    assert b'Sign Up' in response.data

# Add more tests for POST requests and other routes as needed