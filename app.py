from fastapi import FastAPI

from routes.users import router as users_router
from routes.health import router as health_router

app = FastAPI(
    title="x402-users",
    version="1.0.0"
)

app.include_router(users_router)
app.include_router(health_router)


@app.get("/")
def home():

    return {

        "service":"x402-users",

        "status":"running"

    }
