from contextlib import asynccontextmanager
from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse
from database import create_db_and_tables
from routers import auth, items, orders

BASE_DIR = Path(__file__).resolve().parent


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield


app = FastAPI(lifespan=lifespan)

app.include_router(auth.router)
app.include_router(items.router)
app.include_router(orders.router)


@app.get("/", include_in_schema=False)
async def serve_frontend():
    return FileResponse(BASE_DIR / "index.html")
