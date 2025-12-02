# Ejemplos de Uso de la API AERO-OODA-IA

## 🚀 Inicio Rápido

### Verificar Estado del Sistema

```bash
curl http://localhost:8000/health
```

## 📊 Ciclo OODA Completo

### Ejecutar Ciclo Completo (Bash/cURL)

```bash
curl -X POST "http://localhost:8000/ooda/start_loop" \
  -H "Content-Type: application/json" \
  -d '{
    "sector": "Aviation",
    "operation_type": "Flight Operations",
    "priorities": ["Safety", "Efficiency", "Cost"],
    "model": "llama3",
    "dry_run": false,
    "num_coas": 3
  }'
```

### Ejecutar Ciclo Completo (Python)

```python
import requests

url = "http://localhost:8000/ooda/start_loop"
payload = {
    "sector": "Aviation",
    "operation_type": "Flight Operations",
    "priorities": ["Safety", "Efficiency", "Cost"],
    "model": "llama3",
    "dry_run": False,
    "num_coas": 3
}

response = requests.post(url, json=payload)
result = response.json()

print(f"Loop ID: {result['loop_id']}")
print(f"Status: {result['status']}")
print(f"Duration: {result['duration_seconds']:.2f}s")
print(f"Score: {result['summary']['overall_score']:.2f}%")
```

### Ejecutar Ciclo Completo (JavaScript/Node.js)

```javascript
const axios = require('axios');

const runOODALoop = async () => {
  const response = await axios.post('http://localhost:8000/ooda/start_loop', {
    sector: 'Aviation',
    operation_type: 'Flight Operations',
    priorities: ['Safety', 'Efficiency', 'Cost'],
    model: 'llama3',
    dry_run: false,
    num_coas: 3
  });

  console.log('Loop ID:', response.data.loop_id);
  console.log('Status:', response.data.status);
  console.log('Duration:', response.data.duration_seconds, 's');
  console.log('Score:', response.data.summary.overall_score, '%');
};

runOODALoop();
```

## 🔍 Fases Individuales

### Fase OBSERVE

```bash
curl -X POST "http://localhost:8000/ooda/observe" \
  -H "Content-Type: application/json" \
  -d '{
    "sector": "Aviation"
  }'
```

### Fase ORIENT

```bash
curl -X POST "http://localhost:8000/ooda/orient" \
  -H "Content-Type: application/json" \
  -d '{
    "sector": "Aviation",
    "model": "llama3"
  }'
```

### Fase DECIDE

```bash
curl -X POST "http://localhost:8000/ooda/decide" \
  -H "Content-Type: application/json" \
  -d '{
    "sector": "Aviation",
    "model": "llama3",
    "num_coas": 5
  }'
```

### Fase ACT

```bash
curl -X POST "http://localhost:8000/ooda/act" \
  -H "Content-Type: application/json" \
  -d '{
    "dry_run": true
  }'
```

## 📈 Reportes y Estadísticas

### Obtener Reporte del Último Loop

```bash
curl "http://localhost:8000/ooda/report?format=json"
```

### Obtener Reporte de un Loop Específico

```bash
curl "http://localhost:8000/ooda/report?loop_id=LOOP-0001&format=json"
```

### Obtener Historial

```bash
# Últimos 10 loops
curl "http://localhost:8000/ooda/history?limit=10"

# Últimos 50 loops
curl "http://localhost:8000/ooda/history?limit=50"
```

### Obtener Estadísticas

```bash
curl "http://localhost:8000/ooda/statistics"
```

## 🎯 Casos de Uso Específicos

### Caso 1: Gestión de Flota Aeronáutica

```bash
curl -X POST "http://localhost:8000/ooda/start_loop" \
  -H "Content-Type: application/json" \
  -d '{
    "sector": "Aviation",
    "operation_type": "Fleet Management",
    "priorities": [
      "Aircraft Availability",
      "Maintenance Efficiency",
      "Cost Optimization"
    ],
    "model": "llama3",
    "dry_run": false
  }'
```

### Caso 2: Análisis Empresarial

```bash
curl -X POST "http://localhost:8000/ooda/start_loop" \
  -H "Content-Type: application/json" \
  -d '{
    "sector": "Business",
    "operation_type": "Strategic Analysis",
    "priorities": [
      "Revenue Growth",
      "Cost Reduction",
      "Market Share"
    ],
    "model": "mistral",
    "dry_run": false
  }'
```

### Caso 3: Monitoreo en Tiempo Real

```python
import requests
import time

def monitor_operations():
    """Ejecuta ciclos OODA continuamente"""
    while True:
        response = requests.post(
            "http://localhost:8000/ooda/start_loop",
            json={
                "sector": "Aviation",
                "operation_type": "Real-time Monitoring",
                "model": "llama3",
                "dry_run": False
            }
        )

        result = response.json()

        # Verificar alertas críticas
        orient = result['summary']['orient']
        if orient['high_severity_risks'] > 0:
            print(f"⚠️  ALERTA: {orient['high_severity_risks']} riesgos críticos")
            # Enviar notificación, escalar, etc.

        # Esperar antes del próximo ciclo
        time.sleep(60)  # Cada minuto

monitor_operations()
```

## 🔧 Configuración Avanzada

### Usar Modelo Diferente

```bash
# Con Mistral
curl -X POST "http://localhost:8000/ooda/start_loop" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "mistral",
    "dry_run": false
  }'

# Con Qwen
curl -X POST "http://localhost:8000/ooda/start_loop" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen",
    "dry_run": false
  }'
```

### Modo Dry Run (Simulación)

```bash
curl -X POST "http://localhost:8000/ooda/start_loop" \
  -H "Content-Type: application/json" \
  -d '{
    "dry_run": true
  }'
```

## 📊 Análisis de Resultados

### Python: Análisis Detallado

```python
import requests
import json

# Ejecutar loop
response = requests.post("http://localhost:8000/ooda/start_loop", json={})
result = response.json()

# Analizar resultados
loop_id = result['loop_id']
summary = result['summary']

print(f"\n{'='*70}")
print(f"ANÁLISIS CICLO OODA: {loop_id}")
print(f"{'='*70}")

# OBSERVE
observe = summary['observe']
print(f"\nOBSERVE:")
print(f"  Fuentes: {observe['sources_collected']}")
print(f"  Alertas: {observe['alerts']}")
print(f"  Calidad: {observe['data_quality']:.1f}%")

# ORIENT
orient = summary['orient']
print(f"\nORIENT:")
print(f"  Riesgos totales: {orient['risks_identified']}")
print(f"  Riesgos críticos: {orient['high_severity_risks']}")
print(f"  Oportunidades: {orient['opportunities']}")
print(f"  Estado: {orient['overall_status'].upper()}")

# DECIDE
decide = summary['decide']
print(f"\nDECIDE:")
print(f"  COAs generados: {decide['coas_generated']}")
print(f"  COA recomendado: {decide['recommended_coa']}")

# ACT
act = summary['act']
print(f"\nACT:")
print(f"  Acciones: {act['actions_completed']}/{act['actions_planned']}")
print(f"  Estado: {act['execution_status'].upper()}")

# Score general
print(f"\nSCORE GENERAL: {summary['overall_score']:.2f}%")
print(f"{'='*70}\n")
```

## 🔄 Integración con Otros Sistemas

### Webhook para Alertas

```python
import requests

def check_and_alert():
    """Verifica riesgos y envía webhooks"""
    response = requests.post("http://localhost:8000/ooda/start_loop", json={})
    result = response.json()

    high_risks = result['summary']['orient']['high_severity_risks']

    if high_risks > 0:
        # Enviar webhook a Slack, Teams, etc.
        webhook_url = "https://hooks.slack.com/services/YOUR/WEBHOOK/URL"
        requests.post(webhook_url, json={
            "text": f"⚠️ OODA Alert: {high_risks} high severity risks detected",
            "loop_id": result['loop_id']
        })
```

## 📱 Ejemplos con Diferentes Clientes

### PowerShell

```powershell
$body = @{
    sector = "Aviation"
    model = "llama3"
    dry_run = $false
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8000/ooda/start_loop" `
    -Method Post `
    -Body $body `
    -ContentType "application/json"
```

### Go

```go
package main

import (
    "bytes"
    "encoding/json"
    "fmt"
    "net/http"
)

func main() {
    payload := map[string]interface{}{
        "sector": "Aviation",
        "model": "llama3",
        "dry_run": false,
    }

    jsonData, _ := json.Marshal(payload)
    resp, _ := http.Post(
        "http://localhost:8000/ooda/start_loop",
        "application/json",
        bytes.NewBuffer(jsonData),
    )

    var result map[string]interface{}
    json.NewDecoder(resp.Body).Decode(&result)

    fmt.Printf("Loop ID: %s\n", result["loop_id"])
    fmt.Printf("Status: %s\n", result["status"])
}
```

## 🔐 Mejores Prácticas

1. **Usar dry_run para testing**: Siempre prueba primero en modo simulación
2. **Monitorear performance**: Revisa duration_seconds para optimización
3. **Revisar logs**: Verifica logs para debugging
4. **Configurar timeouts**: Para loops de larga duración
5. **Manejar errores**: Implementa retry logic para llamadas API

## 📞 Soporte

Para documentación completa, visita: `http://localhost:8000/docs`
