import pytest
from app import create_app, db

@pytest.fixture
def client():
    app = create_app()
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_homepage(client):
    response = client.get('/')
    assert response.status_code == 200
    assert b'What to do in a Kindergarden' in response.data

def test_activities_page(client):
    response = client.get('/activities')
    assert response.status_code == 200
    assert b'Dейности' in response.data

def test_rules_page(client):
    response = client.get('/rules')
    assert response.status_code == 200
    assert b'Правила и регламенти' in response.data

def test_contact_page(client):
    response = client.get('/contact')
    assert response.status_code == 200
    assert b'Контакти' in response.data

def test_visit_request_form(client):
    data = {
        'name': 'John Doe',
        'email': 'john.doe@example.com',
        'phone': '1234567890',
        'message': 'I want to visit the kindergarten'
    }
    response = client.post('/visit-request', data=data, follow_redirects=True)
    assert response.status_code == 200
    assert b'Благодарим ви за заявката!' in response.data

def test_event_calendar(client):
    response = client.get('/event-calendar')
    assert response.status_code == 200
    assert b'Календар на събития' in response.data

def test_gallery(client):
    response = client.get('/gallery')
    assert response.status_code == 200
    assert b'Галерия с фотографии' in response.data
