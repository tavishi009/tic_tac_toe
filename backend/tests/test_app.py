import pytest
from app import app, game


@pytest.fixture
def client():
    game.reset()  # the game is global, so reset it before every test
    return app.test_client()


def test_get_state(client):
    res = client.get("/api/state")
    assert res.status_code == 200
    assert res.get_json()["current_player"] == "X"


def test_valid_move(client):
    res = client.post("/api/move", json={"row": 0, "col": 0})
    assert res.status_code == 200
    data = res.get_json()
    assert data["board"][0][0] == "X"
    assert data["current_player"] == "O"


def test_taken_cell_returns_400(client):
    client.post("/api/move", json={"row": 0, "col": 0})
    res = client.post("/api/move", json={"row": 0, "col": 0})
    assert res.status_code == 400
    assert "error" in res.get_json()


def test_missing_fields_returns_400(client):
    res = client.post("/api/move", json={"row": 0})
    assert res.status_code == 400


def test_non_json_body_returns_400(client):
    res = client.post("/api/move", data="hello")
    assert res.status_code == 400


def test_string_row_returns_400(client):
    res = client.post("/api/move", json={"row": "1", "col": 0})
    assert res.status_code == 400


def test_reset(client):
    client.post("/api/move", json={"row": 0, "col": 0})
    res = client.post("/api/reset")
    assert res.get_json()["board"][0][0] == ""