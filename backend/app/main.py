from pathlib import Path
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from app.database import Base, engine
from app import models
from app.routes import auth, search, trips, admin

Base.metadata.create_all(bind=engine)

app = FastAPI(title="YatraCompare API", version="1.0.0",
              description="Travel comparison MVP")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Restrict to your production domain before public launch.
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(auth.router, prefix="/api")
app.include_router(search.router, prefix="/api")
app.include_router(trips.router, prefix="/api")
app.include_router(admin.router, prefix="/api")

@app.get("/api/health")
def health():
    return {"status": "ok", "service": "YatraCompare"}

FRONTEND = Path(__file__).resolve().parents[2] / "frontend"
@app.get("/", include_in_schema=False)
def home():
    return FileResponse(FRONTEND / "index.html")

app.mount("/", StaticFiles(directory=FRONTEND, html=True), name="frontend")
