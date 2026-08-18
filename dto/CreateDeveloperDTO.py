from pydantic import BaseModel

class CreateDeveloperDTO(BaseModel):
    name:str