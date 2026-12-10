from fastapi import FastAPI
from pydantic import BaseModel, Field
from joblib import load
from pathlib import Path
import numpy as np

# Inicializar la API
app = FastAPI(
    title="Tasador de Viviendas — Regresión Lineal",
    description="API para predecir precios de viviendas según superficie en metros cuadrados",
    version="1.0.0",
    docs_url="/docs",   # Swagger disponible aquí
    redoc_url="/redoc"
)

# Ruta al modelo entrenado
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "linear_model.joblib"

# Cargar el modelo al iniciar la API
modelo = load(MODEL_PATH)

# Esquema de datos con Pydantic
class DatosVivienda(BaseModel):
    area: float = Field(
        gt=0,
        description="Superficie en metros cuadrados",
        example=100.0
    )

# Respuesta de predicción
class RespuestaPrediccion(BaseModel):
    area: float
    precio_estimado: float
    mensaje: str

# Ruta de bienvenida
@app.get("/", summary="Información de la API")
def bienvenida():
    return {
        "mensaje": "API del Tasador de Viviendas funcionando correctamente",
        "documentacion": "/docs"
    }

# Ruta de predicción
@app.post("/predecir", response_model=RespuestaPrediccion, summary="Predecir precio de vivienda")
def predecir(datos: DatosVivienda):
    """
    Realiza una predicción del precio de una vivienda a partir de su superficie en m².
    """
    # Preparar los datos para el modelo
    entrada = np.array([[datos.area]])
    
    # Realizar la predicción
    precio = modelo.predict(entrada)[0]
    precio_redondeado = round(float(precio), 2)
    
    return RespuestaPrediccion(
        area=datos.area,
        precio_estimado=precio_redondeado,
        mensaje=f"Para {datos.area} m², el precio estimado es: ${precio_redondeado:,.2f} COP"
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
