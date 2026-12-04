import subprocess
import sys
import time

import httpx


def test_flujo_sistema_real():
    cmd = [sys.executable, "-m", "uvicorn", "api:app", "--port", "8091"]
    proc = subprocess.Popen(cmd)
    try:
        time.sleep(2)
        assert httpx.get("http://127.0.0.1:8091/health").status_code == 200
        body = {"sala": "tradicional", "boletos": 1}
        r = httpx.post("http://127.0.0.1:8091/reservar", json=body)
        assert r.status_code == 200
        assert r.json()["total"] == 99.0
    finally:
        proc.terminate()