from pydantic import BaseModel, Field, ConfigDict


class Producto(BaseModel):
    model_config = ConfigDict(validate_assignment=True) # Permite la validación de los campos al asignarles un nuevo valor
    id: int
    nombre: str = Field(min_length=1)
    descripcion: str | None = Field(default=None, min_length=1)
    precio: float = Field(gt=0)
    stock: int = Field(ge=0)
    categoria_id: int
