# Guía de Despliegue - AERO-OODA-IA

## 🚀 Opciones de Despliegue

### 1. Desarrollo Local

#### Instalación Rápida

```bash
# Clonar repositorio
git clone <repo-url>
cd aero_ooda_ia

# Ejecutar instalador
./install.sh

# Iniciar sistema
./quickstart.sh
```

#### Instalación Manual

```bash
# Crear entorno virtual
python3 -m venv venv
source venv/bin/activate

# Instalar dependencias
pip install -r infra/requirements.txt

# Configurar variables de entorno
cp .env.example .env

# Iniciar Ollama
ollama serve &

# Descargar modelo
ollama pull llama3

# Iniciar API
python -m uvicorn api.main:app --reload
```

### 2. Docker (Recomendado para Producción)

#### Docker Compose (Todo en uno)

```bash
cd infra
docker-compose up -d
```

Esto inicia:
- Servicio Ollama (puerto 11434)
- API AERO-OODA-IA (puerto 8000)

#### Verificar servicios

```bash
# Ver logs
docker-compose logs -f

# Verificar estado
docker-compose ps

# Detener servicios
docker-compose down
```

#### Build manual

```bash
# Build imagen
docker build -t aero-ooda-ia:latest -f infra/Dockerfile .

# Ejecutar contenedor
docker run -d \
  --name aero-ooda-api \
  -p 8000:8000 \
  -e OLLAMA_URL=http://ollama:11434 \
  aero-ooda-ia:latest
```

### 3. Producción con Kubernetes

#### deployment.yaml

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: aero-ooda-api
spec:
  replicas: 3
  selector:
    matchLabels:
      app: aero-ooda-api
  template:
    metadata:
      labels:
        app: aero-ooda-api
    spec:
      containers:
      - name: api
        image: aero-ooda-ia:latest
        ports:
        - containerPort: 8000
        env:
        - name: OLLAMA_URL
          value: "http://ollama-service:11434"
        - name: DATABASE_URL
          valueFrom:
            secretKeyRef:
              name: db-credentials
              key: connection-string
        resources:
          requests:
            memory: "512Mi"
            cpu: "500m"
          limits:
            memory: "2Gi"
            cpu: "2000m"
---
apiVersion: v1
kind: Service
metadata:
  name: aero-ooda-api
spec:
  selector:
    app: aero-ooda-api
  ports:
  - port: 80
    targetPort: 8000
  type: LoadBalancer
```

#### Desplegar en Kubernetes

```bash
# Aplicar deployment
kubectl apply -f deployment.yaml

# Verificar pods
kubectl get pods

# Ver logs
kubectl logs -f deployment/aero-ooda-api

# Exponer servicio
kubectl port-forward service/aero-ooda-api 8000:80
```

### 4. Cloud Platforms

#### AWS (EC2 + RDS)

```bash
# 1. Lanzar EC2 instance (Ubuntu 22.04)
# 2. Conectar vía SSH

# Instalar Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sh get-docker.sh

# Clonar repositorio
git clone <repo-url>
cd aero_ooda_ia

# Configurar base de datos RDS
export DATABASE_URL="postgresql://user:pass@rds-endpoint:5432/oodadb"

# Iniciar con Docker Compose
cd infra
docker-compose up -d

# Configurar security group
# - Abrir puerto 8000 para API
# - Abrir puerto 11434 para Ollama (solo interno)
```

#### Google Cloud Platform (Cloud Run)

```bash
# Build y push imagen
gcloud builds submit --tag gcr.io/PROJECT_ID/aero-ooda-api

# Deploy a Cloud Run
gcloud run deploy aero-ooda-api \
  --image gcr.io/PROJECT_ID/aero-ooda-api \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --set-env-vars OLLAMA_URL=http://ollama-service:11434
```

#### Azure (Container Instances)

```bash
# Crear resource group
az group create --name aero-ooda-rg --location eastus

# Deploy container
az container create \
  --resource-group aero-ooda-rg \
  --name aero-ooda-api \
  --image aero-ooda-ia:latest \
  --dns-name-label aero-ooda-api \
  --ports 8000 \
  --environment-variables OLLAMA_URL=http://ollama:11434
```

## 🔧 Configuración de Producción

### Variables de Entorno

```bash
# .env production
OLLAMA_URL=http://ollama:11434
OLLAMA_MODEL=llama3

# Base de datos PostgreSQL para producción
DATABASE_URL=postgresql://user:password@localhost:5432/ooda_production

# API
API_HOST=0.0.0.0
API_PORT=8000

# Logging
LOG_LEVEL=WARNING
LOG_FILE=/var/log/ooda/ooda_system.log

# Performance
WORKERS=4
```

### Configuración de Uvicorn para Producción

```bash
# Con múltiples workers
uvicorn api.main:app \
  --host 0.0.0.0 \
  --port 8000 \
  --workers 4 \
  --log-level warning \
  --access-log
```

### Nginx como Reverse Proxy

```nginx
# /etc/nginx/sites-available/aero-ooda-api

upstream ooda_api {
    server 127.0.0.1:8000;
}

server {
    listen 80;
    server_name api.aero-ooda.com;

    location / {
        proxy_pass http://ooda_api;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;

        # Timeouts para loops largos
        proxy_read_timeout 300s;
        proxy_connect_timeout 300s;
    }
}
```

## 🔐 Seguridad

### 1. Autenticación API

Agregar middleware de autenticación:

```python
# api/auth.py
from fastapi import Security, HTTPException
from fastapi.security.api_key import APIKeyHeader

API_KEY_HEADER = APIKeyHeader(name="X-API-Key")

async def verify_api_key(api_key: str = Security(API_KEY_HEADER)):
    if api_key != "your-secret-api-key":
        raise HTTPException(status_code=403, detail="Invalid API Key")
```

### 2. HTTPS con Let's Encrypt

```bash
# Instalar certbot
sudo apt-get install certbot python3-certbot-nginx

# Obtener certificado
sudo certbot --nginx -d api.aero-ooda.com

# Auto-renovación
sudo certbot renew --dry-run
```

### 3. Rate Limiting

```python
# Agregar a api/main.py
from slowapi import Limiter
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter

@app.post("/ooda/start_loop")
@limiter.limit("10/minute")
async def start_loop():
    ...
```

## 📊 Monitoreo

### 1. Health Checks

```bash
# Configurar health check endpoint
curl http://localhost:8000/health

# Respuesta esperada:
# {"status": "healthy", "ollama_available": true}
```

### 2. Prometheus Metrics

```python
# Agregar metrics
from prometheus_client import Counter, Histogram

loop_counter = Counter('ooda_loops_total', 'Total OODA loops executed')
loop_duration = Histogram('ooda_loop_duration_seconds', 'OODA loop duration')

# En loop_manager.py
loop_counter.inc()
with loop_duration.time():
    result = execute_loop()
```

### 3. Logging Centralizado

```yaml
# docker-compose.yml - agregar logging
logging:
  driver: "json-file"
  options:
    max-size: "10m"
    max-file: "3"
```

## 🔄 CI/CD

### GitHub Actions

```yaml
# .github/workflows/deploy.yml
name: Deploy AERO-OODA-IA

on:
  push:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Run tests
        run: |
          pip install -r infra/requirements.txt
          pytest

  deploy:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - name: Deploy to production
        run: |
          # Deploy script here
```

## 📈 Escalabilidad

### 1. Load Balancer

```bash
# HAProxy configuration
frontend ooda_frontend
    bind *:80
    default_backend ooda_backend

backend ooda_backend
    balance roundrobin
    server ooda1 10.0.1.10:8000 check
    server ooda2 10.0.1.11:8000 check
    server ooda3 10.0.1.12:8000 check
```

### 2. Base de Datos

```bash
# PostgreSQL con replicación
# Master-slave setup para alta disponibilidad

# Master (read-write)
DATABASE_URL=postgresql://user:pass@master:5432/ooda

# Slaves (read-only)
DATABASE_READ_URL=postgresql://user:pass@slave1:5432/ooda
```

### 3. Cache Redis

```python
# Agregar cache para resultados frecuentes
import redis

redis_client = redis.Redis(host='localhost', port=6379)

# Cache resultados de loops
redis_client.setex(f"loop:{loop_id}", 3600, json.dumps(result))
```

## 🔄 Backup y Recuperación

### Backup de Base de Datos

```bash
# PostgreSQL backup diario
pg_dump -h localhost -U ooda_user ooda_production > backup_$(date +%Y%m%d).sql

# Restaurar
psql -h localhost -U ooda_user ooda_production < backup_20240101.sql
```

### Backup de Configuración

```bash
# Backup automático
tar -czf config_backup.tar.gz .env ai/prompts/ rules/

# Restaurar
tar -xzf config_backup.tar.gz
```

## 🚨 Troubleshooting

### Ollama no conecta

```bash
# Verificar servicio
curl http://localhost:11434/api/tags

# Reiniciar Ollama
pkill ollama
ollama serve
```

### Base de datos llena

```bash
# Limpiar loops antiguos (más de 30 días)
python -c "
from db.database import Database
db = Database()
# Agregar lógica de limpieza
"
```

### Alto uso de memoria

```bash
# Limitar workers
uvicorn api.main:app --workers 2

# Monitorear
htop
docker stats
```

## 📞 Soporte

Para problemas de despliegue, contactar: [soporte]
