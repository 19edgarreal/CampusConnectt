
import sqlite3
import pytest

from app import app
from routes import api_routes, event_routes


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def create_database(path, tables):
    connection = sqlite3.connect(path)
    connection.executescript(tables)
    connection.close()


def test_home_page(client):
    response = client.get("/")
    assert response.status_code == 200


def test_login_page(client):
    response = client.get("/login")
    assert response.status_code == 200


def test_api_page(client, tmp_path, monkeypatch):
    database = tmp_path / "test.db"

    create_database(database, """
        CREATE TABLE api_data (
            title TEXT,
            description TEXT,
            category TEXT
        );

        INSERT INTO api_data VALUES (
            'Weather',
            'Sunny',
            'Weather'
        );
    """)

    monkeypatch.setattr(api_routes, "DB_PATH", str(database))
    monkeypatch.setattr(
        api_routes.OpenMeteoAPI,
        "run",
        lambda self: None
    )

    response = client.get("/api")
    assert response.status_code == 200


def test_events_page(client, tmp_path, monkeypatch):
    database = tmp_path / "test.db"

    create_database(database, """
        CREATE TABLE events (
            title TEXT,
            location TEXT,
            date TEXT
        );

        CREATE TABLE external_events (
            title TEXT,
            location TEXT,
            date TEXT,
            description TEXT
        );

        INSERT INTO events VALUES (
            'Campus Event',
            'AIC',
            '2026-12-20'
        );
    """)

    monkeypatch.setattr(event_routes, "DB_PATH", str(database))
    monkeypatch.setattr(
        event_routes.EventScraper,
        "run",
        lambda self: None
    )

    response = client.get("/events")
    assert response.status_code == 200
