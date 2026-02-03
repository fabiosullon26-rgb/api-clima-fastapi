from fastapi import FastAPI
from app.routes.clima import router as clima_router

app = FastAPI(title="API Clima")

app.include_router(clima_router)

@app.get("/")
def root():
    return {"mensaje": "API Clima funcionando"}

