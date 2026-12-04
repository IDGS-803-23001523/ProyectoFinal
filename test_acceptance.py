from fastapi.testclient import TestClient

from api import FLAGS, app

client = TestClient(app)


def test_aceptacion_usuario_reserva_con_combo():
    # Given: el operador activa el Feature Flag de combos
    FLAGS["combos"] = True
    # When: el cliente compra 2 boletos tradicionales + combo pareja
    body = {"sala": "tradicional", "boletos": 2, "combo": "pareja"}
    r = client.post("/reservar", json=body)
    # Then: responde 200 con subtotal 380 + 10% servicio (38) = 418
    assert r.status_code == 200
    assert r.json()["total"] == 418.0