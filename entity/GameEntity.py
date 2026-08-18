from sqlmodel import SQLModel, Field, Relationship

class GameEntity(SQLModel, table=True):
    __tablename__ = "games"

    id: int | None = Field(default=None, primary_key=True)
    name: str
    players_count: int | None
    developer_id: int | None = Field(
        default=None,
        foreign_key="developers.id"
    )
    developer: "DeveloperEntity" = Relationship(
        back_populates="games"
    )