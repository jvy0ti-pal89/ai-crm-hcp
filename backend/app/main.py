from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import logging

from . import routes, models
from .database import Base, engine

app = FastAPI(title="AI CRM HCP - Log Interaction", version="1.0.0")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Restrict this in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Create database tables on startup
@app.on_event("startup")
def startup():
    try:
        Base.metadata.create_all(bind=engine)
        logging.info("Database tables ensured.")
    except Exception as e:
        logging.exception("Failed to create/ensure database tables: %s", e)


# Register API routes
app.include_router(routes.router)


@app.get("/")
def root():
    return {"message": "AI CRM HCP API is running"}


@app.get("/health")
def health():
    return {"status": "ok"}
