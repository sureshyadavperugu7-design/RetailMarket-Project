from unittest.mock import patch, MagicMock

from app import app


def test_home():
    client = app.test_client()

    response = client.get("/")

    assert response.status_code == 200
    assert response.get_json() == {
        "message": "Retail Marketplace Application"
    }


def test_health():
    client = app.test_client()

    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {
        "status": "healthy"
    }


@patch("app.get_db_connection")
def test_db_health_success(mock_db_connection):
    mock_connection = MagicMock()
    mock_db_connection.return_value = mock_connection

    client = app.test_client()
    response = client.get("/db-health")

    assert response.status_code == 200
    assert response.get_json() == {
        "database": "connected"
    }

    mock_connection.cursor.return_value.execute.assert_called_once_with(
        "SELECT 1"
    )
    mock_connection.close.assert_called_once()


@patch("app.get_db_connection")
def test_db_health_failure(mock_db_connection):
    import mysql.connector

    mock_db_connection.side_effect = mysql.connector.Error(
        "Database unavailable"
    )

    client = app.test_client()
    response = client.get("/db-health")

    assert response.status_code == 503
    assert response.get_json() == {
        "database": "unavailable"
    }
