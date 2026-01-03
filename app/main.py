from fastapi import FastAPI
from app.api import system

app = FastAPI(
    title="Robot Control API",
    version="0.1.0"
)

app.include_router(system.router, prefix="/system", tags=["system"])
#app.include_router(leds.router, prefix="/leds", tags=["leds"])
