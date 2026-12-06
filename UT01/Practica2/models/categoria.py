from pydantic import BaseModel, Field, ConfigDict


class Categoria(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    id: int
    nombre: str = Field(min_length=1)
    descripcion: str | None = Field(default=None, min_length=1)
