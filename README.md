# AERO-OODA-IA System

Sistema completo de OODA Loop (Observe-Orient-Decide-Act) asistido por Inteligencia Artificial usando Ollama, diseñado para aplicaciones aeronáuticas y empresariales.

## 🎯 Descripción

AERO-OODA-IA es una implementación completa de la metodología OODA Loop de John Boyd, potenciada por IA local mediante Ollama. El sistema permite:

- **Observar**: Recopilar datos de múltiples fuentes (telemetría, clima, operaciones, KPIs)
- **Orientar**: Analizar contexto, identificar riesgos y oportunidades
- **Decidir**: Generar y evaluar Cursos de Acción (COAs)
- **Actuar**: Ejecutar acciones y monitorear resultados

## 🏗️ Arquitectura

```
aero_ooda_ia/
├── ooda/              # Agentes OODA Loop
│   ├── observe.py     # Fase 1: Observación
│   ├── orient.py      # Fase 2: Orientación
│   ├── decide.py      # Fase 3: Decisión
│   ├── act.py         # Fase 4: Acción
│   └── loop_manager.py # Orquestador del ciclo
├── ai/                # Integración con IA
│   ├── ollama_client.py
│   └── prompts/       # Prompts por fase
├── data/              # Fuentes de datos
│   ├── sources/       # Datos aeronáuticos y empresariales
│   └── processors/    # Normalización e indicadores
├── rules/             # Reglas de negocio
│   ├── business_rules.py
│   └── aviation_rules.py
├── api/               # API REST (FastAPI)
│   ├── main.py
│   ├── router_ooda.py
│   └── schemas.py
├── db/                # Base de datos
│   ├── database.py
│   └── models.py
├── reports/           # Generación de reportes
├── infra/             # Infraestructura
│   ├── Dockerfile
│   ├── docker-compose.yml
│   └── requirements.txt
└── tests/             # Suite de tests
```

## 🚀 Inicio Rápido

### Prerequisitos

- Docker y Docker Compose
- Python 3.11+
- Ollama (opcional para IA)

### Instalación con Docker

```bash
# Clonar repositorio
git clone <repo-url>
cd aero_ooda_ia

# Iniciar servicios con Docker Compose
cd infra
docker-compose up -d

# El sistema estará disponible en:
# - API: http://localhost:8000
# - Docs: http://localhost:8000/docs
# - Ollama: http://localhost:11434
```

### Instalación Manual

```bash
# Crear entorno virtual
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate

# Instalar dependencias
pip install -r infra/requirements.txt

# Iniciar Ollama (en otra terminal)
ollama serve

# Descargar modelo (recomendado: llama3)
ollama pull llama3

# Iniciar API
python -m uvicorn api.main:app --reload
```

## 📖 Uso

### API REST

#### Ejecutar Ciclo OODA Completo

```bash
curl -X POST "http://localhost:8000/ooda/start_loop" \
  -H "Content-Type: application/json" \
  -d '{
    "sector": "Aviation",
    "operation_type": "Flight Operations",
    "model": "llama3",
    "dry_run": false
  }'
```

#### Ejecutar Fases Individuales

```bash
# OBSERVE
curl -X POST "http://localhost:8000/ooda/observe"

# ORIENT
curl -X POST "http://localhost:8000/ooda/orient"

# DECIDE
curl -X POST "http://localhost:8000/ooda/decide"

# ACT
curl -X POST "http://localhost:8000/ooda/act"
```

#### Obtener Reporte

```bash
curl "http://localhost:8000/ooda/report?format=json"
```

#### Verificar Estado del Sistema

```bash
curl "http://localhost:8000/health"
```

### Uso Programático

```python
from ooda.loop_manager import OODALoopManager
from ai.ollama_client import OllamaClient
from data.sources import flight_data, business_data

# Inicializar
ollama_client = OllamaClient()
loop_manager = OODALoopManager(ollama_client=ollama_client)

# Registrar fuentes de datos
loop_manager.register_data_source("flight_data", flight_data.get_flight_data)
loop_manager.register_data_source("kpi_data", business_data.get_kpi_data)

# Ejecutar ciclo OODA
context = {
    "sector": "Aviation",
    "model": "llama3"
}

result = loop_manager.run_full_loop(context=context, dry_run=False)

# Ver resultados
print(f"Loop {result['loop_id']} completado")
print(f"Score: {result['summary']['overall_score']:.2f}%")
print(f"Riesgos: {result['summary']['orient']['risks_identified']}")
print(f"COA Recomendado: {result['summary']['decide']['recommended_coa']}")
```

## 🎯 Casos de Uso

### Aviación

- **Gestión de flota**: Monitoreo de aeronaves, mantenimiento predictivo
- **Operaciones de vuelo**: Análisis de rutas, clima, tráfico aéreo
- **Gestión de riesgos**: Evaluación de condiciones operacionales
- **Optimización de recursos**: Asignación de aeronaves y tripulaciones

### Empresarial

- **Inteligencia competitiva**: Análisis de mercado y competencia
- **Optimización operacional**: KPIs, recursos, proyectos
- **Gestión de riesgos**: Financieros, operacionales, compliance
- **Toma de decisiones**: COAs basados en datos y análisis IA

## 🧪 Tests

```bash
# Ejecutar todos los tests
pytest

# Con coverage
pytest --cov=. --cov-report=html

# Tests específicos
pytest tests/test_ooda.py
pytest tests/test_ai_integration.py
```

## 📊 Modelos de IA Soportados

El sistema funciona con cualquier modelo de Ollama:

- **llama3**: Recomendado (balance calidad/velocidad)
- **mistral**: Excelente para análisis táctico
- **qwen**: Bueno para análisis multilingüe
- **phi3**: Ligero, ideal para recursos limitados

```bash
# Descargar modelos
ollama pull llama3
ollama pull mistral
ollama pull qwen
```

## 🔧 Configuración

### Variables de Entorno

```bash
# .env
OLLAMA_URL=http://localhost:11434
DATABASE_URL=sqlite:///ooda_system.db
LOG_LEVEL=INFO
```

### Personalizar Fuentes de Datos

```python
def mi_fuente_de_datos(context):
    return {
        "source": "mi_fuente",
        "data": {...},
        "timestamp": datetime.utcnow().isoformat()
    }

loop_manager.register_data_source("mi_fuente", mi_fuente_de_datos)
```

### Personalizar Reglas de Negocio

```python
from rules.business_rules import BusinessRulesEngine

class MisReglas(BusinessRulesEngine):
    def evaluate_risks(self, observations):
        risks = super().evaluate_risks(observations)
        # Agregar lógica personalizada
        return risks
```

## 📈 Métricas y Monitoreo

El sistema registra:

- **Loops ejecutados**: Total, exitosos, fallidos
- **Performance**: Duración, scores, calidad de datos
- **Riesgos**: Identificados, severidad, mitigación
- **Acciones**: Ejecutadas, completadas, fallidas

Acceso a estadísticas:

```bash
curl "http://localhost:8000/ooda/statistics"
```

## 🤝 Contribuir

1. Fork el repositorio
2. Crear rama feature (`git checkout -b feature/nueva-funcionalidad`)
3. Commit cambios (`git commit -am 'Agregar funcionalidad'`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Crear Pull Request

## 📝 Licencia

[Especificar licencia]

## 👥 Autores

Sistema AERO-OODA-IA desarrollado para aplicaciones aeronáuticas y empresariales.

## 📞 Soporte

- Documentación: `/docs` endpoint
- Issues: GitHub Issues
- Email: [contacto]

## 🔄 Roadmap

- [ ] Dashboard web interactivo
- [ ] Integración con más fuentes de datos reales
- [ ] Soporte para múltiples modelos de IA simultáneos
- [ ] Sistema de alertas push
- [ ] Integración con Grafana/Prometheus
- [ ] Modo de aprendizaje continuo
- [ ] API de streaming para eventos en tiempo real

## ⚡ Performance

- Ciclo OODA completo: ~5-30 segundos (según modelo IA)
- Fase OBSERVE: ~1-2 segundos
- Fase ORIENT: ~3-10 segundos (con IA)
- Fase DECIDE: ~2-8 segundos (con IA)
- Fase ACT: ~1-5 segundos

## 🔒 Seguridad

- Sin almacenamiento de datos sensibles por defecto
- IA local (Ollama) - no envía datos a servicios externos
- SQLite local o PostgreSQL configurable
- API sin autenticación por defecto (agregar según necesidad)

---

**AERO-OODA-IA System v1.0.0** - Sistema OODA Loop Inteligente
