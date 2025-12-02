#!/usr/bin/env python3
"""
Ejemplo de uso del sistema AERO-OODA-IA
"""
import logging
from ooda.loop_manager import OODALoopManager
from ai.ollama_client import OllamaClient
from data.sources import flight_data, business_data
from reports.generator import ReportGenerator

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)


def main():
    """Ejemplo de ejecución del ciclo OODA completo"""

    logger.info("="*70)
    logger.info("EJEMPLO DE USO - SISTEMA AERO-OODA-IA")
    logger.info("="*70)

    # 1. Inicializar cliente Ollama
    logger.info("\n1. Inicializando cliente Ollama...")
    ollama_client = OllamaClient()

    if ollama_client.is_available():
        logger.info("✓ Ollama disponible")
        models = ollama_client.list_models()
        logger.info(f"  Modelos: {models}")
    else:
        logger.warning("⚠ Ollama no disponible - continuando sin IA")
        ollama_client = None

    # 2. Inicializar Loop Manager
    logger.info("\n2. Inicializando OODA Loop Manager...")
    loop_manager = OODALoopManager(ollama_client=ollama_client)

    # 3. Registrar fuentes de datos
    logger.info("\n3. Registrando fuentes de datos...")

    # Fuentes aeronáuticas
    loop_manager.register_data_source("flight_data", flight_data.get_flight_data)
    loop_manager.register_data_source("weather_data", flight_data.get_weather_data)
    loop_manager.register_data_source("notam_data", flight_data.get_notam_data)
    loop_manager.register_data_source("maintenance_data", flight_data.get_maintenance_data)
    loop_manager.register_data_source("operations", flight_data.get_operations_data)

    # Fuentes empresariales
    loop_manager.register_data_source("kpi_data", business_data.get_kpi_data)
    loop_manager.register_data_source("market_data", business_data.get_market_data)
    loop_manager.register_data_source("resource_data", business_data.get_resource_data)

    logger.info("✓ Fuentes de datos registradas")

    # 4. Definir contexto
    context = {
        "sector": "Aviation",
        "operation_type": "Flight Operations Management",
        "priorities": ["Safety", "Efficiency", "Customer Satisfaction"],
        "model": "llama3",
        "num_coas": 3
    }

    logger.info(f"\n4. Contexto de ejecución:")
    logger.info(f"   Sector: {context['sector']}")
    logger.info(f"   Operación: {context['operation_type']}")
    logger.info(f"   Modelo IA: {context['model']}")

    # 5. Ejecutar ciclo OODA completo
    logger.info("\n5. Ejecutando ciclo OODA completo...")
    logger.info("-" * 70)

    result = loop_manager.run_full_loop(context=context, dry_run=True)

    # 6. Mostrar resultados
    logger.info("\n" + "="*70)
    logger.info("RESULTADOS DEL CICLO OODA")
    logger.info("="*70)

    logger.info(f"\nLoop ID: {result['loop_id']}")
    logger.info(f"Estado: {result['status'].upper()}")
    logger.info(f"Duración: {result['duration_seconds']:.2f} segundos")
    logger.info(f"Score General: {result['summary'].get('overall_score', 0):.2f}%")

    # Resumen por fase
    logger.info("\n" + "-"*70)
    logger.info("RESUMEN POR FASE")
    logger.info("-"*70)

    observe = result['summary'].get('observe', {})
    logger.info(f"\nOBSERVE:")
    logger.info(f"  - Fuentes: {observe.get('sources_collected', 0)}")
    logger.info(f"  - Alertas: {observe.get('alerts', 0)}")
    logger.info(f"  - Calidad datos: {observe.get('data_quality', 0):.1f}%")

    orient = result['summary'].get('orient', {})
    logger.info(f"\nORIENT:")
    logger.info(f"  - Riesgos: {orient.get('risks_identified', 0)}")
    logger.info(f"  - Riesgos críticos: {orient.get('high_severity_risks', 0)}")
    logger.info(f"  - Oportunidades: {orient.get('opportunities', 0)}")
    logger.info(f"  - Estado: {orient.get('overall_status', 'N/A').upper()}")

    decide = result['summary'].get('decide', {})
    logger.info(f"\nDECIDE:")
    logger.info(f"  - COAs generados: {decide.get('coas_generated', 0)}")
    logger.info(f"  - COA recomendado: {decide.get('recommended_coa', 'N/A')}")

    act = result['summary'].get('act', {})
    logger.info(f"\nACT:")
    logger.info(f"  - Acciones planificadas: {act.get('actions_planned', 0)}")
    logger.info(f"  - Acciones completadas: {act.get('actions_completed', 0)}")

    # 7. Generar reporte
    logger.info("\n" + "="*70)
    logger.info("REPORTE TÁCTICO")
    logger.info("="*70)

    report_gen = ReportGenerator()
    tactical_report = report_gen.generate_tactical_report(result)
    print("\n" + tactical_report)

    # 8. Mostrar estadísticas
    logger.info("\n" + "="*70)
    logger.info("ESTADÍSTICAS DEL SISTEMA")
    logger.info("="*70)

    stats = loop_manager.get_loop_statistics()
    logger.info(f"\nTotal loops: {stats.get('total_loops', 0)}")
    logger.info(f"Exitosos: {stats.get('successful_loops', 0)}")
    logger.info(f"Fallidos: {stats.get('failed_loops', 0)}")

    logger.info("\n" + "="*70)
    logger.info("EJEMPLO COMPLETADO")
    logger.info("="*70)


if __name__ == "__main__":
    main()
