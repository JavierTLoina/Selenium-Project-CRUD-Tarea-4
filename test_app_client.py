import pytest

from app.app import app as flask_app
from app.models import db, Task


@pytest.fixture
def client():
    flask_app.config['TESTING'] = True
    flask_app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'

    with flask_app.app_context():
        db.drop_all()
        db.create_all()

    with flask_app.test_client() as client:
        yield client


def test_homepage_shows_brand(client):
    rv = client.get('/')
    assert rv.status_code == 200
    assert b'ITLA Task Manager' in rv.data


def test_login_redirects_to_tasks(client):
    rv = client.get('/tasks')
    assert rv.status_code == 200
    assert b'Lista de Tareas' in rv.data


def test_create_task_and_listed(client):
    rv = client.get('/task/create')
    assert rv.status_code == 200

    rv2 = client.post('/task/create', data={'title': 'Tarea de prueba'}, follow_redirects=True)
    assert rv2.status_code == 200
    assert b'Tarea de prueba' in rv2.data


def test_update_task(client):
    with flask_app.app_context():
        t = Task(title='Original')
        db.session.add(t)
        db.session.commit()
        tid = t.id

    rv = client.get(f'/task/update/{tid}')
    assert rv.status_code == 200

    rv2 = client.post(f'/task/update/{tid}', data={'title': 'Modificada'}, follow_redirects=True)
    assert rv2.status_code == 200
    assert b'Modificada' in rv2.data


def test_delete_task(client):
    with flask_app.app_context():
        t = Task(title='Para borrar')
        db.session.add(t)
        db.session.commit()
        tid = t.id

    rv = client.get(f'/task/delete/{tid}', follow_redirects=True)
    assert rv.status_code == 200
    assert b'Para borrar' not in rv.data
