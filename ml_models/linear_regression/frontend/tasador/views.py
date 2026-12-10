from django.shortcuts import render
import requests
import os

# Hacemos load_dotenv opcional para no bloquear el arranque
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

API_URL = os.environ.get("API_URL", "http://127.0.0.1:8000/predecir")

def index(request):
    resultado = None
    error = None
    
    if request.method == "POST":
        area = request.POST.get("area")
        if not area:
            error = "Por favor ingresa los metros cuadrados"
        else:
            try:
                area_valor = float(area)
                if area_valor <= 0:
                    error = "El valor debe ser mayor a cero"
                else:
                    resp = requests.post(
                        API_URL,
                        json={"area": area_valor},
                        timeout=15
                    )
                    if resp.status_code == 200:
                        datos = resp.json()
                        resultado = {
                            "area": area_valor,
                            "precio_estimado": datos["precio_estimado"],
                            "mensaje": datos["mensaje"]
                        }
                    else:
                        error = "El servicio no pudo procesar la solicitud"
            except ValueError:
                error = "Ingresa un número válido"
            except requests.exceptions.ConnectionError:
                error = "No se pudo conectar con la API. Verifica que esté corriendo."
            except Exception as e:
                error = f"Error: {str(e)}"
    
    return render(request, "index.html", {
        "resultado": resultado,
        "error": error
    })
