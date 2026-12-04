from fastapi.testclient import TestClient

from api import FLAGS, app

client = TestClient(app)


def test_reserva_y_observabilidad():
    FLAGS["combos"] = False
    r = client.post("/reservar", json={"sala": "tradicional", "boletos": 2})
    assert r.status_code == 200
    assert "X-Trace-ID" in r.headers
    assert "cinepass_peticiones_total" in client.get("/metrics").text


def test_activar_feature_flag():
    r = client.put("/features/combos", json={"habilitado": True})
    assert r.status_code == 200
    body = {"sala": "vip", "boletos": 1, "combo": "palomitas"}
    r2 = client.post("/reservar", json=body)
    assert r2.status_code == 200
    assert r2.json()["subtotal"] == 260.0