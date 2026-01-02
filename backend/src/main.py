import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.database import init_db
from src.utils.seeder import seed_status, seed_units, seed_parameters, seed_satellites

from src.routes import health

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
# Include routes
app.include_router(health.router, tags=["health"])
