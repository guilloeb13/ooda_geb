"""
FastAPI Application - AERO-OODA-IA System
Sistema OODA Loop asistido por IA con Ollama
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.schemas import HealthResponse
from api.router_ooda import router as ooda_router, set_loop_manager
from ooda.loop_manager import OODALoopManager
from ai.ollama_client import OllamaClient
from rules.business_rules import BusinessRulesEngine
from rules.aviation_rules import AviationRulesEngine
from db.database import Database
from data.sources import flight_data, business_data
from ooda.act import ActionType
import logging
from datetime import datetime
import os

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Crear aplicación FastAPI
app = FastAPI(
    title="AERO-OODA-IA System",
    description="Sistema OODA Loop para aviación y empresas asistido por IA",
    version="1.0.0"
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Variables globales
loop_manager = None
ollama_client = None
database = None


@app.on_event("startup")
async def startup_event():
    """Inicialización al arrancar la aplicación"""
    global loop_manager, ollama_client, database

    logger.info("="*60)
    logger.info("INICIANDO AERO-OODA-IA SYSTEM")
    logger.info("="*60)

    # Inicializar Ollama client
    ollama_url = os.getenv("OLLAMA_URL", "http://localhost:11434")
    ollama_client = OllamaClient(base_url=ollama_url)

    if ollama_client.is_available():
        logger.info("✓ Ollama conectado exitosamente")
        models = ollama_client.list_models()
        logger.info(f"  Modelos disponibles: {models}")
    else:
        logger.warning("⚠ Ollama no disponible - sistema funcionará sin IA")

    # Inicializar base de datos
    db_url = os.getenv("DATABASE_URL", "sqlite:///ooda_system.db")
    database = Database(db_url=db_url)
    database.create_tables()
    logger.info(f"✓ Base de datos inicializada: {db_url}")

    # Inicializar motores de reglas
    business_rules = BusinessRulesEngine()
    aviation_rules = AviationRulesEngine()
    logger.info("✓ Motores de reglas inicializados")

    # Inicializar Loop Manager
    loop_manager = OODALoopManager(
        ollama_client=ollama_client,
        rules_engine=business_rules,  # Podrías combinar ambos
        database=database
    )
    logger.info("✓ OODA Loop Manager inicializado")

    # Registrar fuentes de datos aeronáuticos
    loop_manager.register_data_source("flight_data", flight_data.get_flight_data)
    loop_manager.register_data_source("weather_data", flight_data.get_weather_data)
    loop_manager.register_data_source("notam_data", flight_data.get_notam_data)
    loop_manager.register_data_source("adsb_data", flight_data.get_adsb_data)
    loop_manager.register_data_source("maintenance_data", flight_data.get_maintenance_data)
    loop_manager.register_data_source("operations", flight_data.get_operations_data)
    logger.info("✓ Fuentes de datos aeronáuticos registradas")

    # Registrar fuentes de datos empresariales
    loop_manager.register_data_source("kpi_data", business_data.get_kpi_data)
    loop_manager.register_data_source("market_data", business_data.get_market_data)
    loop_manager.register_data_source("resource_data", business_data.get_resource_data)
    loop_manager.register_data_source("project_data", business_data.get_project_data)
    loop_manager.register_data_source("compliance_data", business_data.get_compliance_data)
    logger.info("✓ Fuentes de datos empresariales registradas")

    # Registrar handlers de acciones (ejemplos simples)
    def alert_handler(action):
        logger.info(f"[ALERT] {action.get('description')}")
        return {"status": "alert_sent", "message": action.get("description")}

    def command_handler(action):
        logger.info(f"[COMMAND] {action.get('description')}")
        return {"status": "command_executed", "message": action.get("description")}

    loop_manager.register_action_handler(ActionType.ALERT, alert_handler)
    loop_manager.register_action_handler(ActionType.COMMAND, command_handler)
    loop_manager.register_action_handler(ActionType.COMMUNICATION, alert_handler)
    loop_manager.register_action_handler(ActionType.MONITORING, command_handler)
    logger.info("✓ Action handlers registrados")

    # Establecer loop manager en routers
    set_loop_manager(loop_manager)

    logger.info("="*60)
    logger.info("✓ SISTEMA AERO-OODA-IA LISTO")
    logger.info("="*60)


@app.get("/", tags=["Root"])
async def root():
    """Endpoint raíz"""
    return {
        "message": "AERO-OODA-IA System",
        "version": "1.0.0",
        "description": "Sistema OODA Loop asistido por IA para aviación y empresas",
        "endpoints": {
            "health": "/health",
            "docs": "/docs",
            "ooda": "/ooda/*"
        }
    }


@app.get("/health", response_model=HealthResponse, tags=["System"])
async def health_check():
    """Verifica el estado del sistema"""
    ollama_available = False
    if ollama_client:
        ollama_available = ollama_client.is_available()

    return HealthResponse(
        status="healthy",
        timestamp=datetime.utcnow().isoformat(),
        version="1.0.0",
        ollama_available=ollama_available
    )


# Incluir routers
app.include_router(ooda_router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
