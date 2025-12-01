from fastapi import FastAPI
from backend.app.api.database import Base, engine
from backend.app.api.routes import reports

Base.metadata.create_all(bind=engine)

app = FastAPI(title="GutTrack API")

app.include_router(reports.router)
