import streamlit as st
import cv2
import numpy as np
from PIL import Image
import os
import urllib.request

# Configuración de la página
st.set_page_config(
    page_title="Detector de Rostros — Machine Learning",
    page_icon="👤",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Estilos personalizados
st.markdown("""
    <style>
    * {
        font-family: 'Segoe UI', system-ui, sans-serif;
    }
    .main-header {
        background: linear-gradient(135deg, #1e40af 0%, #3b82f6 100%);
        padding: 2.5rem;
        border-radius: 16px;
        text-align: center;
        color: white;
        margin-bottom: 2rem;
        box-shadow: 0 4px 20px rgba(0,0,0,0.1);
    }
    .main-header h1 {
        margin: 0;
        font-size: 2.2rem;
        font-weight: 700;
    }
    .main-header p {
        margin: 0.5rem 0 0 0;
        font-size: 1.1rem;
        opacity: 0.9;
    }
    .info-card {
        background: #f0f7ff;
        border-left: 4px solid #3b82f6;
        padding: 1.25rem;
        border-radius: 8px;
        margin-bottom: 1.5rem;
    }
    .success-box {
        background: #f0fdf4;
        border-left: 4px solid #22c55e;
        padding: 1rem;
        border-radius: 8px;
    }
    .result-box {
        background: #f8fafc;
        padding: 1.5rem;
        border-radius: 12px;
        text-align: center;
        margin-top: 1rem;
    }
    .face-count {
        font-size: 2rem;
        font-weight: 700;
        color: #1e40af;
    }
    .footer {
        text-align: center;
        color: #64748b;
        font-size: 0.85rem;
        margin-top: 3rem;
        padding-top: 1.5rem;
        border-top: 1px solid #e2e8f0;
    }
    </style>
""", unsafe_allow_html=True)

# Encabezado principal
st.markdown("""
    <div class="main-header">
        <h1>👤 Detector de Rostros</h1>
        <p>Modelo de Machine Learning — Algoritmo Haar Cascade</p>
    </div>
""", unsafe_allow_html=True)

# Cargar modelo con descarga automática
@st.cache_resource
def cargar_modelo():
    # Primero intenta cargar desde varias rutas posibles
    rutas_posibles = [
        os.path.join(os.path.dirname(__file__), "haarcascade_frontalface_default.xml"),
        "haarcascade_frontalface_default.xml",
        os.path.join(os.path.dirname(cv2.__file__), "data", "haarcascade_frontalface_default.xml")
    ]
    
    for ruta in rutas_posibles:
        if os.path.exists(ruta):
            clasificador = cv2.CascadeClassifier(ruta)
            if not clasificador.empty():
                return clasificador
    
    # Si no encuentra el archivo, lo descarga
    st.info("Descargando modelo de detección de rostros...")
    url = "https://raw.githubusercontent.com/opencv/opencv/master/data/haarcascades/haarcascade_frontalface_default.xml"
    nombre_archivo = "haarcascade_frontalface_default.xml"
    
    try:
        urllib.request.urlretrieve(url, nombre_archivo)
        clasificador = cv2.CascadeClassifier(nombre_archivo)
        if not clasificador.empty():
            return clasificador
    except Exception as e:
        st.error(f"No se pudo descargar el modelo: {e}")
    
    return None

detector = cargar_modelo()

if detector is None:
    st.error("❌ No se pudo cargar el modelo de detección")
    st.stop()

st.markdown("""
    <div class="success-box">
        ✅ Modelo cargado correctamente — Listo para detectar rostros
    </div>
""", unsafe_allow_html=True)

# Información del proyecto
st.markdown("""
    <div class="info-card">
        <strong>ℹ️ ¿Cómo funciona?</strong><br>
        El modelo utiliza el algoritmo <strong>Haar Cascade</strong>, entrenado con miles de imágenes 
        para reconocer patrones visuales que identifican rostros. Sube una imagen o usa tu cámara 
        para ver el resultado.
    </div>
""", unsafe_allow_html=True)

# Pestañas
tab1, tab2 = st.tabs(["📷 Subir Imagen", "📹 Usar Cámara"])

with tab1:
    st.subheader("Sube una imagen para detectar rostros")
    archivo = st.file_uploader("Selecciona una imagen", type=["jpg", "jpeg", "png"])
    
    if archivo is not None:
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Imagen Original")
            imagen = Image.open(archivo).convert("RGB")
            st.image(imagen, use_column_width=True)
        
        with col2:
            st.subheader("Resultado")
            imagen_np = np.array(imagen)
            gris = cv2.cvtColor(imagen_np, cv2.COLOR_RGB2GRAY)
            rostros = detector.detectMultiScale(
                gris,
                scaleFactor=1.1,
                minNeighbors=5,
                minSize=(40, 40)
            )
            
            for (x, y, w, h) in rostros:
                cv2.rectangle(imagen_np, (x, y), (x + w, y + h), (0, 255, 0), 3)
            
            st.image(imagen_np, use_column_width=True)
        
        st.markdown(f"""
            <div class="result-box">
                <div>Rostros detectados</div>
                <div class="face-count">{len(rostros)}</div>
            </div>
        """, unsafe_allow_html=True)

with tab2:
    st.subheader("Toma una foto con tu cámara")
    foto = st.camera_input("Captura de rostro")
    
    if foto is not None:
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Foto Original")
            imagen = Image.open(foto).convert("RGB")
            st.image(imagen, use_column_width=True)
        
        with col2:
            st.subheader("Resultado")
            imagen_np = np.array(imagen)
            gris = cv2.cvtColor(imagen_np, cv2.COLOR_RGB2GRAY)
            rostros = detector.detectMultiScale(
                gris,
                scaleFactor=1.1,
                minNeighbors=5,
                minSize=(40, 40)
            )
            
            for (x, y, w, h) in rostros:
                cv2.rectangle(imagen_np, (x, y), (x + w, y + h), (0, 255, 0), 3)
            
            st.image(imagen_np, use_column_width=True)
        
        st.markdown(f"""
            <div class="result-box">
                <div>Rostros detectados</div>
                <div class="face-count">{len(rostros)}</div>
            </div>
        """, unsafe_allow_html=True)

# Pie de página
st.markdown("""
    <div class="footer">
        <strong>SENA — Servicio Nacional de Aprendizaje</strong><br>
        Programa de Análisis y Desarrollo de Software — ADSO<br>
        Proyecto de Inteligencia Artificial Aplicada
    </div>
""", unsafe_allow_html=True)
