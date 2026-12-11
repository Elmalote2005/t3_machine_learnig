import streamlit as st
import cv2
import numpy as np
from PIL import Image

# Configuración de la página
st.set_page_config(
    page_title="Detector de Rostros — Machine Learning",
    page_icon="👤",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Cargar el modelo que viene con OpenCV
@st.cache_resource
def cargar_clasificador():
    # ✅ Usa el modelo incluido en OpenCV — sin descargas externas
    ruta_modelo = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    clasificador = cv2.CascadeClassifier(ruta_modelo)
    
    if clasificador.empty():
        st.error("❌ No se pudo cargar el modelo de detección")
        return None
    return clasificador

clasificador = cargar_clasificador()

# Estilos
st.markdown("""
    <style>
    * { font-family: 'Segoe UI', system-ui, sans-serif; }
    .main-header {
        background: linear-gradient(135deg, #1e40af 0%, #3b82f6 100%);
        padding: 2rem;
        border-radius: 16px;
        text-align: center;
        color: white;
        margin-bottom: 2rem;
    }
    .success-box {
        background: #f0fdf4;
        border-left: 4px solid #22c55e;
        padding: 1rem;
        border-radius: 8px;
        margin-bottom: 1.5rem;
    }
    .info-card {
        background: #f0f7ff;
        border-left: 4px solid #3b82f6;
        padding: 1.25rem;
        border-radius: 8px;
        margin-bottom: 1.5rem;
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

# Encabezado
st.markdown("""
    <div class="main-header">
        <h1>👤 Detector de Rostros</h1>
        <p>Modelo de Machine Learning — OpenCV Haar Cascade</p>
    </div>
""", unsafe_allow_html=True)

if clasificador is None:
    st.stop()

st.markdown("""
    <div class="success-box">
        ✅ Modelo cargado correctamente — Listo para detectar rostros
    </div>
""", unsafe_allow_html=True)

st.markdown("""
    <div class="info-card">
        <strong>¿Cómo funciona?</strong><br>
        Este proyecto utiliza <strong>Haar Cascade de OpenCV</strong> para detectar rostros. 
        Sube una imagen o usa tu cámara para ver el resultado.
    </div>
""", unsafe_allow_html=True)

# Función de detección
def detectar_rostros(imagen):
    img_array = np.array(imagen.convert("RGB"))
    gris = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
    rostros = clasificador.detectMultiScale(gris, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))
    
    for (x, y, w, h) in rostros:
        cv2.rectangle(img_array, (x, y), (x+w, y+h), (0, 255, 0), 3)
    
    return img_array, len(rostros)

# Pestañas
tab1, tab2 = st.tabs(["🖼️ Subir Imagen", "📷 Usar Cámara"])

with tab1:
    st.subheader("Sube una imagen")
    archivo = st.file_uploader("Selecciona una imagen", type=["jpg", "jpeg", "png"])
    
    if archivo:
        col1, col2 = st.columns(2)
        imagen = Image.open(archivo).convert("RGB")
        
        with col1:
            st.subheader("Original")
            st.image(imagen, use_container_width=True)
        
        with col2:
            st.subheader("Resultado")
            resultado, cantidad = detectar_rostros(imagen)
            st.image(resultado, use_container_width=True)
        
        st.markdown(f"""
            <div class="result-box">
                <div>Rostros detectados</div>
                <div class="face-count">{cantidad}</div>
            </div>
        """, unsafe_allow_html=True)

with tab2:
    st.subheader("Toma una foto")
    foto = st.camera_input("Toma una foto con tu cámara")
    
    if foto:
        col1, col2 = st.columns(2)
        imagen = Image.open(foto).convert("RGB")
        
        with col1:
            st.subheader("Original")
            st.image(imagen, use_container_width=True)
        
        with col2:
            st.subheader("Resultado")
            resultado, cantidad = detectar_rostros(imagen)
            st.image(resultado, use_container_width=True)
        
        st.markdown(f"""
            <div class="result-box">
                <div>Rostros detectados</div>
                <div class="face-count">{cantidad}</div>
            </div>
        """, unsafe_allow_html=True)

# Pie
st.markdown("""
    <div class="footer">
        <strong>SENA — Servicio Nacional de Aprendizaje</strong><br>
        Programa de Análisis y Desarrollo de Software — ADSO
    </div>
""", unsafe_allow_html=True)
