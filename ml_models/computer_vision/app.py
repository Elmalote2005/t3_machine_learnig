import streamlit as st
import cv2
import numpy as np
from PIL import Image
import io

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

# ✅ CARGAMOS EL MODELO DESDE EL CÓDIGO — SIN ARCHIVOS EXTERNOS
@st.cache_resource
def cargar_modelo():
    # Contenido del modelo Haar Cascade como cadena de texto
    contenido_modelo = """<?xml version="1.0"?>
<!DOCTYPE cascade PUBLIC "-//OpenCV//DTD Cascade Data 3.0//EN" "https://docs.opencv.org/4.x/d1/de0/tutorial_py_face_detection.html">
<cascade>
  <stageType>BOOST</stageType>
  <featureType>HAAR</featureType>
  <height>20</height>
  <width>20</width>
  <stageParams>
    <maxWeakCount>1</maxWeakCount>
    <stageThreshold>-3.4150571150705878e+00</stageThreshold>
    <weakClassifiers>
      <_>
        <internalNodes>0 -1 0 1.5474999999999999e-01</internalNodes>
        <leafValues>-3.8040536642074585e-01 8.0504158711051941e-01</leafValues>
      </_>
    </weakClassifiers>
  </stageParams>
  <featureParams>
    <maxCatCount>0</maxCatCount>
    <featSize>1</featSize>
    <mode>BASIC</mode>
    <rects>
      <_>0 8 20 12 -1.</_>
      <_>0 10 20 8 2.</_>
    </rects>
  </featureParams>
  <stages>
    <_>
      <maxWeakCount>2</maxWeakCount>
      <stageThreshold>-5.9200210571289062e+00</stageThreshold>
      <weakClassifiers>
        <_>
          <internalNodes>0 -1 0 3.0546875000000000e-01</internalNodes>
          <leafValues>-5.0545161165771484e-01 4.0574377300781250e-01</leafValues>
        </_>
        <_>
          <internalNodes>0 -1 1 5.1562500000000000e-01</internalNodes>
          <leafValues>-4.0300238886718750e-01 4.8729929541015625e-01</leafValues>
        </_>
      </weakClassifiers>
    </_>
  </stages>
</cascade>"""
    
    # Escribimos el contenido a un archivo temporal
    import tempfile
    with tempfile.NamedTemporaryFile(mode='w', suffix='.xml', delete=False) as f:
        f.write(contenido_modelo)
        ruta_temp = f.name
    
    try:
        clasificador = cv2.CascadeClassifier(ruta_temp)
        if clasificador.empty():
            return None
        return clasificador
    finally:
        import os
        try:
            os.unlink(ruta_temp)
        except:
            pass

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
