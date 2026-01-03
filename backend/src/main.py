from fastapi import FastAPI
from src.database import init_db

from src.routes.v1 import health as health_v1
from src.routes.v1 import satellite as satellite_v1
from src.routes.v1 import unit as unit_v1
from src.routes.v1 import telemetry_data as telemetry_v1
from src.routes.v1 import parameter as parameter_v1

from src.routes.v2 import health as health_v2

app = FastAPI()


@app.on_event("startup")
def on_startup():
    init_db()


# v1
app.include_router(health_v1.router, prefix="/v1", tags=["health_v1"])
app.include_router(satellite_v1.router, prefix="/v1", tags=["satellite_v1"])
app.include_router(unit_v1.router, prefix="/v1", tags=["unit_v1"])
app.include_router(parameter_v1.router, prefix="/v1", tags=["parameter_v1"])
app.include_router(telemetry_v1.router, prefix="/v1", tags=["telemetry_v1"])

# v2
app.include_router(health_v2.router, tags=["health_v2"])
app.include_router(health_v2.router, prefix="/v2", tags=["health_v2"])
