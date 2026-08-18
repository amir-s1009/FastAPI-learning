from fastapi import FastAPI

from sqlmodel import SQLModel

from database import engine

from router.gamesRouter import router as games_router
from router.developersRouter import router as developers_router

app = FastAPI()

app.include_router(games_router)
app.include_router(developers_router)

@app.on_event("startup")
def on_startup():
    SQLModel.metadata.create_all(engine)