from fastapi import Depends, APIRouter
from dto.CreateGameDTO import CreateGameDTO

from sqlmodel import Session, select

from database import get_session

from entity.GameEntity import GameEntity

router = APIRouter(
    prefix="/games",
    tags=["Games"]
)

@router.post("")
def create_game(data:CreateGameDTO, session:Session = Depends(get_session)):
    game = GameEntity()
    game.name = data.name
    game.developer_id = data.developer_id

    session.add(game)
    session.commit()
    session.refresh(game)

    return game

@router.get("")
def get_games(session:Session = Depends(get_session)):
    statement = select(GameEntity)
    games = session.exec(statement).all()
    return games
