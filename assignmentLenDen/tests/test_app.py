import pytest
from app.app import app as flask_app

@pytest.fixture
def client():
    flask_app.config['TESTING'] = True
    with flask_app.test_client() as client:
        yield client

def test_root(client):
    res = client.get('/')
    assert res.status_code == 200
    assert b"Hello, from your secure web application!" in res.data
