import requests
from fastapi import APIRouter, Depends
from app.schemas.hora import HoraResponse
from app.security import validar_api_key

router = APIRouter(
    prefix="/hora",
    tags=["Hora"],
    dependencies=[Depends(validar_api_key)]
)

@router.get("/{zona}", response_model=HoraResponse)
def obtener_hora(zona: str):
    url = f"https://worldtimeapi.org/api/timezone/{zona}"
    response = requests.get(url)
    data = response.json()

    fecha, hora = data["datetime"].split("T")

    return {
        "ciudad": zona.split("/")[-1],
        "pais": zona.split("/")[0],
        "fecha": fecha,
        "hora": hora[:8],
        "zona_horaria": data["timezone"]
    }
