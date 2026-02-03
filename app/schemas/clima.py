from pydantic import BaseModel

class ClimaResponse(BaseModel):
    ciudad: str
    pais: str
    temperatura: float
    descripcion: str
