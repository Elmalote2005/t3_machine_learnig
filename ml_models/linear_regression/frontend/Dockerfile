# Imagen base de Python
FROM python:3.11-slim

# Establecer directorio de trabajo
WORKDIR /frontend

# Copiar e instalar dependencias
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar todo el código al contenedor
COPY . .

# Exponer el puerto
EXPOSE 8000

# Comando para correr Django en produccion usando Gunicorn
CMD gunicorn core.wsgi:application --bind 0.0.0.0:${PORT:-8000}
