from fastapi import FastAPI
from prometheus_client import Counter, generate_latest
from fastapi.responses import Response
import logging
import time

from opentelemetry import trace

tracer = trace.get_tracer(__name__)

app = FastAPI()

# LOGS
logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

# MÉTRICAS
reservas_total = Counter(
    "reservas_total",
    "Cantidad total de reservas"
)

@app.get("/")
def inicio():
    return {"mensaje": "API funcionando"}

@app.post("/reserva")
def crear_reserva():

    with tracer.start_as_current_span(
        "crear_reserva"
    ):

        logging.info("Nueva reserva creada")

        reservas_total.inc()

        time.sleep(1)

        return {"estado":"ok"}
    
@app.get("/metrics")
def metrics():
    return Response(
        generate_latest(),
        media_type="text/plain"
    )