from pydantic import BaseModel

class HoraResponse(BaseModel):
    ciudad: str
    pais: str
    fecha: str
    hora: str
    zona_horaria: str
