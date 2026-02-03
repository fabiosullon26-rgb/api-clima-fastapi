import os
import requests
from fastapi import APIRouter, Depends, HTTPException
from app.security import validar_api_key

router = APIRouter()

CLIMA_API_KEY = os.getenv("CLIMA_API_KEY")

@router.get("/clima/{ciudad}", dependencies=[Depends(validar_api_key)])
def obtener_clima(ciudad: str):

    # 🔐 Validar que la API Key externa exista
    if not CLIMA_API_KEY:
        raise HTTPException(
            status_code=500,
            detail="CLIMA_API_KEY no está configurada en el servidor"
        )

    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": ciudad,
        "appid": CLIMA_API_KEY,
        "units": "metric",
        "lang": "es"
    }

    try:
        response = requests.get(url, params=params, timeout=5)
    except requests.RequestException:
        raise HTTPException(
            status_code=503,
            detail="No se pudo conectar con el servicio de clima"
        )

    data = response.json()

    # ❌ Ciudad no encontrada
    if response.status_code == 404:
        raise HTTPException(
            status_code=404,
            detail=f"La ciudad '{ciudad}' no fue encontrada"
        )

    # ❌ Error de autenticación con OpenWeather
    if response.status_code == 401:
        raise HTTPException(
            status_code=502,
            detail="Error de autenticación con el proveedor de clima"
        )

    # ❌ Cualquier otro error externo
    if response.status_code != 200:
        raise HTTPException(
            status_code=502,
            detail="Error al consultar el servicio de clima externo"
        )

    # ✅ Respuesta segura (sin KeyError)
    return {
        "ciudad": data.get("name"),
        "pais": data.get("sys", {}).get("country"),
        "temperatura": data.get("main", {}).get("temp"),
        "sensacion_termica": data.get("main", {}).get("feels_like"),
        "humedad": data.get("main", {}).get("humidity"),
        "descripcion": data.get("weather", [{}])[0].get("description")
    }




