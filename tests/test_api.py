from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json() == {"status": "UP"}


def test_endpoint_pedido_basico():
    resp = client.post(
        "/api/pedidos/total",
        json={"items": [{"producto": "TINTO", "cantidad": 2}]},
    )
    assert resp.status_code == 200
    assert resp.json() == {"subtotal": 6000, "descuento": 0, "total": 6000}


def test_fallo_temporal_captura():
    assert False