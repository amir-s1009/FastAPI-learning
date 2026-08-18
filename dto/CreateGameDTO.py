from pydantic import BaseModel, field_validator

class CreateGameDTO(BaseModel):
    name:str
    players_count:int | None = None
    developer_id:int

    @field_validator("players_count")
    @classmethod
    def players_count_validator(cls, value:int | None):
        if not value:return

        if value < 0:
            raise ValueError("تعداد نمیتواند منفی باشد.")
        
        return value