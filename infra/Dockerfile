FROM python:3.11-slim

WORKDIR /app

# Instalar dependencias del sistema
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copiar requirements
COPY infra/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar código de la aplicación
COPY ooda/ ./ooda/
COPY ai/ ./ai/
COPY data/ ./data/
COPY rules/ ./rules/
COPY api/ ./api/
COPY db/ ./db/
COPY reports/ ./reports/

# Crear directorios necesarios
RUN mkdir -p /app/logs /app/data

# Exponer puerto
EXPOSE 8000

# Variables de entorno por defecto
ENV OLLAMA_URL=http://ollama:11434
ENV DATABASE_URL=sqlite:////app/data/ooda_system.db

# Comando de inicio
CMD ["uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "8000"]
