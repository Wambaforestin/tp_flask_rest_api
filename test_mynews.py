
import pytest
from mynews import app

@pytest.fixture()
def config_app():
    app.config.update({
        'TESTING': True
    }
    )
    yield app

@pytest.fixture()
def client(config_app):
    return config_app.test_client()

def test_root(client):
    result = client.get('/')
    assert 0 == len(result.json)

def test_get_fake_news(client):
    result = client.get('/fakenews')
    json_result = result.json
    assert len(json_result) > 0
    for fakenews in json_result:
        assert 'title' in fakenews