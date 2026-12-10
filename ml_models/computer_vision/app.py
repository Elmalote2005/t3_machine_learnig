import streamlit as st
import numpy as np
from PIL import Image
import mediapipe as mp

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
        <p>Modelo de Machine Learning — MediaPipe Face Detection</p>
    </div>
""", unsafe_allow_html=True)

# Inicializar el detector de rostros
@st.cache_resource
def cargar_modelo():
    mp_face_detection = mp.solutions.face_detection
    detector = mp_face_detection.FaceDetection(
        model_detection=0,  # 0 = modelo rápido para imágenes/cámara
        min_detection_confidence=0.5
    )
    return detector

detector = cargar_modelo()

st.markdown("""
    <div class="success-box">
        ✅ Modelo cargado correctamente — Listo para detectar rostros
    </div>
""", unsafe_allow_html=True)

# Información del proyecto
st.markdown("""
    <div class="info-card">
        <strong>¿Cómo funciona?</strong><br>
        Este proyecto utiliza <strong>MediaPipe Face Detection</strong>, una solución de Google 
        que detecta rostros en imágenes y en tiempo real desde la cámara. Sube una imagen 
        o usa tu cámara para ver el resultado.
    </div>
""", unsafe_allow_html=True)

# Función para dibujar recuadros en los rostros
def dibujar_rostros(imagen, resultados):
    altura, ancho = imagen.shape[:2]
    cantidad = 0
    
    if resultados.detections:
        cantidad = len(resultados.detections)
        for deteccion in resultados.detections:
            ubicacion = deteccion.location_data.relative_bounding_box
            x = int(ubicacion.xmin * ancho)
            y = int(ubicacion.ymin * altura)
            w = int(ubicacion.width * ancho)
            h = int(ubicacion.height * altura)
            
            # Dibujar rectángulo
            from PIL import ImageDraw, ImageFont
            draw = ImageDraw.Draw(imagen)
            draw.rectangle([x, y, x + w, y + h], outline=(0, 255, 0), width=4)
    
    return imagen, cantidad

# Pestañas
tab1, tab2 = st.tabs(["Subir Imagen", "Usar Cámara"])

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
            resultados = detector.process(imagen_np)
            imagen_resultado, cantidad = dibujar_rostros(imagen.copy(), resultados)
            st.image(imagen_resultado, use_column_width=True)
        
        st.markdown(f"""
            <div class="result-box">
                <div>Rostros detectados</div>
                <div class="face-count">{cantidad}</div>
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
            resultados = detector.process(imagen_np)
            imagen_resultado, cantidad = dibujar_rostros(imagen.copy(), resultados)
            st.image(imagen_resultado, use_column_width=True)
        
        st.markdown(f"""
            <div class="result-box">
                <div>Rostros detectados</div>
                <div class="face-count">{cantidad}</div>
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
