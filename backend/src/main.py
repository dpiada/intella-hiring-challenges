from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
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


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# v1
app.include_router(health_v1.router, prefix="/v1", tags=["v1", "Health"])
app.include_router(satellite_v1.router, prefix="/v1", tags=["v1", "Satellite"])
app.include_router(unit_v1.router, prefix="/v1", tags=["v1", "Units"])
app.include_router(parameter_v1.router, prefix="/v1", tags=["v1", "Parameters"])
app.include_router(telemetry_v1.router, prefix="/v1", tags=["v1", "Telemetry Data"])

# v2
app.include_router(health_v2.router, tags=["v2", "Health"])
app.include_router(health_v2.router, prefix="/v2", tags=["v2", "Health"])
