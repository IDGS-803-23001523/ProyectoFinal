import json
import logging
import os
import time
import uuid

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import PlainTextResponse
from pydantic import BaseModel

from cine import calcular_total

logging.basicConfig(level=logging.INFO, format="%(message)s")
logger = logging.getLogger("cinepass")

app = FastAPI(title="CinePass API", version=os.getenv("APP_VERSION", "1.0.0"))

# Estrategia de despliegue: Feature Flags
FLAGS = {"combos": os.getenv("FEATURE_COMBOS", "false").lower() == "true"}

# Observabilidad: métricas, registros y trazas
METRICAS = {"peticiones": 0, "reservas_ok": 0, "reservas_error": 0}
LOGS: list[dict] = []
TRAZAS: list[dict] = []


class Reserva(BaseModel):
    sala: str
    boletos: int
    combo: str | None = None


class CambioFlag(BaseModel):
    habilitado: bool


@app.middleware("http")
async def observabilidad(request: Request, call_next):
    inicio = time.perf_counter()
    trace_id = uuid.uuid4().hex
    response = await call_next(request)
    ms = round((time.perf_counter() - inicio) * 1000, 2)

    response.headers["X-Trace-ID"] = trace_id
    METRICAS["peticiones"] += 1

    evento = {
        "trace_id": trace_id,
        "metodo": request.method,
        "ruta": request.url.path,
        "status": response.status_code,
        "ms": ms,
    }
    TRAZAS.append(evento)
    LOGS.append(evento)
    logger.info(json.dumps(evento))
    return response


@app.get("/")
def inicio():
    return {"app": "CinePass API", "version": app.version, "flags": FLAGS}


@app.get("/health")
def health():
    return {"status": "ok", "flags": FLAGS}


@app.get("/features")
def ver_flags():
    return FLAGS


@app.put("/features/{nombre}")
def cambiar_flag(nombre: str, body: CambioFlag):
    if nombre not in FLAGS:
        raise HTTPException(status_code=404, detail="Flag no encontrado")
    FLAGS[nombre] = body.habilitado
    return {"flag": nombre, "habilitado": FLAGS[nombre]}


@app.post("/reservar")
def reservar(datos: Reserva):
    try:
        res = calcular_total(
            datos.sala,
            datos.boletos,
            datos.combo,
            combos_activos=FLAGS["combos"],
        )
        METRICAS["reservas_ok"] += 1
        return res
    except ValueError as err:
        METRICAS["reservas_error"] += 1
        raise HTTPException(status_code=400, detail=str(err)) from err


@app.get("/metrics", response_class=PlainTextResponse)
def metricas():
    return (
        f"cinepass_peticiones_total {METRICAS['peticiones']}\n"
        f"cinepass_reservas_exitosas_total {METRICAS['reservas_ok']}\n"
        f"cinepass_reservas_error_total {METRICAS['reservas_error']}\n"
        f"cinepass_flag_combos {int(FLAGS['combos'])}\n"
    )


@app.get("/logs")
def ver_logs():
    return LOGS[-20:]


@app.get("/trazas")
def ver_trazas():
    return TRAZAS[-20:]