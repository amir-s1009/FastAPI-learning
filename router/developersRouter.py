from fastapi import Depends, APIRouter
from dto.CreateDeveloperDTO import CreateDeveloperDTO

from sqlmodel import Session, select
from sqlalchemy.orm import selectinload

from database import get_session

from entity.DeveloperEntity import DeveloperEntity

router = APIRouter(
    prefix="/developers",
    tags=["Developers"]
)

@router.post("")
def create_developer(data:CreateDeveloperDTO, session:Session = Depends(get_session)):
    developer = DeveloperEntity()
    developer.name = data.name

    session.add(developer)
    session.commit()
    session.refresh(developer)

    return developer

@router.get("")
def get_developers(session:Session = Depends(get_session)):
    statement = select(DeveloperEntity)
    devs = session.exec(statement).all()
    return devs

@router.get("/developers_with_games")
def get_developers_games(session:Session = Depends(get_session)):
    statement = select(DeveloperEntity).options(
        selectinload(DeveloperEntity.games)
    )
    devs_games = session.exec(statement).all()
    return devs_games
