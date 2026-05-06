from fastapi import FastAPI

from app.database import engine, Base
from app.routes import items

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(items.router)
