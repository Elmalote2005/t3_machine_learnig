# 🤖 Taller 3 — Proyectos de Machine Learning

**Instructor:** Carlos Castro | **Estudiante:** Santiago | **Programa:** ADSO — SENA
**Fecha:** 11 de diciembre de 2026

---

## 🏠 Tasador de Viviendas — Regresión Lineal

**¿Cómo funciona?**
Modelo de regresión lineal que estima el precio de una vivienda en pesos colombianos a partir de su superficie en metros cuadrados. El frontend envía la superficie ingresada por el usuario a una API independiente, que devuelve el valor predicho por el modelo entrenado.

**¿Por qué desplegado así?**
Arquitectura desacoplada: el backend con el modelo predictivo se aloja en Render como servicio API liviano, mientras que la interfaz de usuario se despliega por separado en Vercel, aprovechando su velocidad para contenido estático y dinámico.

Tabla

| Componente | Plataforma | Enlace |
| --- | --- | --- |
| Backend API | Render | 🔗 [https://t3-machine-learning.onrender.com](https://t3-machine-learning.onrender.com) |
| Interfaz Web | Vercel | 🔗 [https://frontend-inlnl-vercel-adso22.vercel.app](https://frontend-inlnl-vercel-adso22.vercel.app) |

---

## 🩺 Diagnóstico Clínico — Random Forest

**¿Cómo funciona?**
Modelo de clasificación Random Forest entrenado con 5.000 registros sintéticos que evalúa 34 variables clínicas para sugerir la probabilidad de cinco condiciones médicas: infarto, neumonía, gripe, ansiedad y gastroenteritis. Presenta el diagnóstico con mayor confianza, nivel de urgencia y comparación de probabilidades entre todas las posibles enfermedades.

**¿Por qué desplegado ahí?**
Streamlit Cloud permite desplegar aplicaciones de datos y modelos de Machine Learning de forma directa desde el repositorio, sin configuración adicional de servidores, integrando perfectamente la interfaz web con el modelo en un solo servicio.

Tabla

| Componente | Plataforma | Enlace |
| --- | --- | --- |
| Aplicación completa | Streamlit Cloud | 🔗 [https://t3machinelearning-ujrwel9jj9j5tqesz5v.streamlit.app](https://t3machinelearning-ujrwel9jj9j5tqesz5v.streamlit.app) |

> 
> ⚠️ **Nota:** Esta herramienta es de uso educativo únicamente. No sustituye el diagnóstico de un profesional de la salud.

---

## 👤 Detector de Rostros — Visión por Computadora

**¿Cómo funciona?**
Utiliza el clasificador en cascada Haar Cascade de OpenCV para identificar rasgos faciales en imágenes cargadas por el usuario, dibujando los recuadros de detección sobre cada rostro encontrado.

**¿Por qué desplegado así?**
Después de probar varias plataformas, se logró desplegar exitosamente en Render, ya que soporta de forma más estable las librerías de visión por computadora.

Tabla

| Componente | Plataforma | Enlace |
| --- | --- | --- |
| Aplicación completa | Render | 🔗 [https://t3-machine-learnig-1.onrender.com](https://t3-machine-learnig-1.onrender.com) |

> ⚠️ **Nota:** El plan gratuito de Render suspende la instancia tras periodos de inactividad. La primera visita puede tardar unos segundos en despertar el servicio.

