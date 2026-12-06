from fastapi.testclient import TestClient

from app.core.config import Settings
from app.main import create_app


def test_health_endpoint_reports_process_status() -> None:
    client = TestClient(create_app(Settings()))

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_app_name_comes_from_settings() -> None:
    application = create_app(Settings(app_name="MediCall Test"))

    assert application.title == "MediCall Test"
