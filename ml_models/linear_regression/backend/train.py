import joblib
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# Predecir precios de viviendas según la superficie en m2

# Datos de entrenamiento X y y
x = np.array([[70], [80], [95], [100], [110], [120], [130], [140], [150]])  # metros cuadrados de superficie

# precios de las viviendas
y = np.array([42000000, 80000000, 90000000, 150000000, 180000000, 210000000, 240000000, 270000000, 300000000])

# Entrenar el modelo de regresión lineal
model = LinearRegression()
model.fit(x, y)

# # Predicciones de prueba
# y_pred = model.predict(x)

# # Imprimir los coeficientes del modelo
# print("Coeficiente de regresión:", model.coef_)
# print("Intercepto:", model.intercept_)

# # Graficar datos reales
# plt.scatter(x, y, color='blue', label='Datos reales')

# # Graficar la línea de regresión
# plt.plot(x, y_pred, color='red', label='Línea de regresión')

# #Agregar etiquetas y titulos
# plt.xlabel('Superficie (m2)')
# plt.ylabel('Precio (COP)')
# plt.title('Regresión Lineal - Predicción de Precios de Viviendas (m2)')
# plt.legend()
# plt.grid(True)

# # Mostrar la gráfica
# plt.show()

# Guardar (Serializar) el modelo entrenado en un archivo
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "linear_model.joblib"

joblib.dump(model, MODEL_PATH)
