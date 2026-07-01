import pytest
from app import create_app, db

@pytest.fixture
def client():
    app = create_app()
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

@pytest.fixture
def init_db():
    db.create_all()
    yield
    db.session.remove()
    db.drop_all()

def test_home_page(client):
    response = client.get('/')
    assert response.status_code == 200
    assert b'Добре дошли в KinderGarden!' in response.data

def test_services_page(client):
    response = client.get('/services')
    assert response.status_code == 200
    assert b'Услуги' in response.data

def test_gallery_page(client):
    response = client.get('/gallery')
    assert response.status_code == 200
    assert b'Галерия' in response.data

def test_blog_page(client):
    response = client.get('/blog')
    assert response.status_code == 200
    assert b'Блог' in response.data

def test_contact_page(client):
    response = client.get('/contact')
    assert response.status_code == 200
    assert b'Контакти' in response.data

def test_submit_enrollment_form(client, init_db):
    data = {
        'name': 'John Doe',
        'email': 'john.doe@example.com',
        'phone': '1234567890',
        'message': 'I want to enroll my child.'
    }
    response = client.post('/enroll', data=data, follow_redirects=True)
    assert response.status_code == 200
    assert b'Благодарим ви за записаността!' in response.data

def test_blog_post_creation(client, init_db):
    data = {
        'title': 'New Blog Post',
        'content': 'This is the content of the new blog post.',
        'author_name': 'Admin'
    }
    response = client.post('/admin/blog', data=data, follow_redirects=True)
    assert response.status_code == 200
    assert b'Новият пост е успешно добавен!' in response.data

def test_gallery_image_upload(client, init_db):
    with open('tests/test_image.jpg', 'rb') as f:
        data = {
            'title': 'Test Image',
            'description': 'This is a test image.'
        }
        files = {'image_url': (f, 'test_image.jpg')}
        response = client.post('/admin/gallery', data=data, files=files, follow_redirects=True)
    assert response.status_code == 200
    assert b'Снимката е успешно добавена!' in response.data

def test_contact_form_submission(client):
    data = {
        'name': 'John Doe',
        'email': 'john.doe@example.com',
        'message': 'Test message.'
    }
    response = client.post('/contact', data=data, follow_redirects=True)
    assert response.status_code == 200
    assert b'Благодарим ви за съобщението!' in response.data
