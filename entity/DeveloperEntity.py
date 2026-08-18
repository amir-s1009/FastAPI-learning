from sqlmodel import SQLModel, Field, Relationship
# from typing import TYPE_CHECKING

# if TYPE_CHECKING:
#     from entity.GameEntity import GameEntity

class DeveloperEntity(SQLModel, table=True):
    __tablename__ = "developers"

    id: int | None = Field(default=None, primary_key=True)
    name: str
    games: list["GameEntity"] = Relationship(back_populates="developer")
