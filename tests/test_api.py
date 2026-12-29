from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from backend.database import Base, get_db
from backend.main import app


def test_health_and_issues_crud(tmp_path):
    db_path = tmp_path / "test_issues.db"
    engine = create_engine(
        f"sqlite:///{db_path}", connect_args={"check_same_thread": False}
    )
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    Base.metadata.create_all(bind=engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    client = TestClient(app)

    # Health check
    health = client.get("/health")
    assert health.status_code == 200
    assert health.json() == {"status": "ok"}

    # Normal create + read
    created = client.post("/issues", json={"title": "Mobile layout bug", "priority": "high"})
    assert created.status_code == 201
    issue_id = created.json()["id"]

    fetched = client.get(f"/issues/{issue_id}")
    assert fetched.status_code == 200
    assert fetched.json()["title"] == "Mobile layout bug"

    # Invalid input
    invalid = client.post("/issues", json={"title": "a", "priority": "high"})
    assert invalid.status_code in (400, 422)

    # Not found / denied-style lookup
    missing = client.get("/issues/999999")
    assert missing.status_code == 404

    app.dependency_overrides.clear()