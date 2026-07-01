import pytest
from app import app, db, User, Product

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
        yield client
        with app.app_context():
            db.session.remove()
            db.drop_all()

def test_register_user(client):
    response = client.post('/register', data=dict(
        username='testuser',
        email='test@example.com',
        password='password123',
        confirm_password='password123'
    ), follow_redirects=True)
    assert b'Registration successful!' in response.data
    user = User.query.filter_by(username='testuser').first()
    assert user is not None

def test_login_user(client):
    client.post('/register', data=dict(
        username='testuser',
        email='test@example.com',
        password='password123',
        confirm_password='password123'
    ), follow_redirects=True)
    response = client.post('/login', data=dict(
        username='testuser',
        password='password123'
    ), follow_redirects=True)
    assert b'Welcome, testuser!' in response.data

def test_add_product(client):
    client.post('/register', data=dict(
        username='testuser',
        email='test@example.com',
        password='password123',
        confirm_password='password123'
    ), follow_redirects=True)
    client.post('/login', data=dict(
        username='testuser',
        password='password123'
    ), follow_redirects=True)
    response = client.post('/add_product', data=dict(
        name='Test Car',
        description='This is a test car.',
        price=1000.00,
        image='test_image.jpg'
    ), follow_redirects=True)
    assert b'Product added successfully!' in response.data
    product = Product.query.filter_by(name='Test Car').first()
    assert product is not None

def test_delete_product(client):
    client.post('/register', data=dict(
        username='testuser',
        email='test@example.com',
        password='password123',
        confirm_password='password123'
    ), follow_redirects=True)
    client.post('/login', data=dict(
        username='testuser',
        password='password123'
    ), follow_redirects=True)
    response = client.post('/add_product', data=dict(
        name='Test Car',
        description='This is a test car.',
        price=1000.00,
        image='test_image.jpg'
    ), follow_redirects=True)
    product_id = Product.query.filter_by(name='Test Car').first().id
    response = client.post('/delete_product', data=dict(
        product_id=product_id
    ), follow_redirects=True)
    assert b'Product deleted successfully!' in response.data
    product = Product.query.get(product_id)
    assert product is None

def test_profile_page(client):
    client.post('/register', data=dict(
        username='testuser',
        email='test@example.com',
        password='password123',
        confirm_password='password123'
    ), follow_redirects=True)
    client.post('/login', data=dict(
        username='testuser',
        password='password123'
    ), follow_redirects=True)
    response = client.get('/profile')
    assert b'Welcome, testuser!' in response.data
