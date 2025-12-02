#!/usr/bin/env python3
"""
Escenario de Ejemplo: Gestión de Operaciones Aeronáuticas
Caso de uso real: Airline Operations Center (AOC)
"""
import logging
from ooda.loop_manager import OODALoopManager
from ai.ollama_client import OllamaClient
from data.sources import flight_data
from reports.generator import ReportGenerator
from datetime import datetime

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def aviation_scenario():
    """
    Escenario: Centro de Control de Operaciones Aéreas

    Contexto:
    - Aerolínea con 5 aeronaves en operación
    - Condiciones meteorológicas variables
    - Mantenimiento programado y no programado
    - Necesidad de toma de decisiones en tiempo real
    """

    logger.info("="*80)
    logger.info("ESCENARIO AERONÁUTICO: OPERATIONS CONTROL CENTER")
    logger.info("="*80)

    # 1. Configurar sistema
    logger.info("\n[1/5] Inicializando sistema OODA para aviación...")

    ollama_client = OllamaClient()
    if not ollama_client.is_available():
        logger.warning("⚠️  Ollama no disponible - continuando sin IA avanzada")
        ollama_client = None

    loop_manager = OODALoopManager(ollama_client=ollama_client)

    # 2. Registrar fuentes de datos aeronáuticas
    logger.info("[2/5] Configurando fuentes de datos aeronáuticas...")

    loop_manager.register_data_source("flight_telemetry", flight_data.get_flight_data)
    loop_manager.register_data_source("weather_conditions", flight_data.get_weather_data)
    loop_manager.register_data_source("notam_system", flight_data.get_notam_data)
    loop_manager.register_data_source("adsb_traffic", flight_data.get_adsb_data)
    loop_manager.register_data_source("maintenance_system", flight_data.get_maintenance_data)
    loop_manager.register_data_source("operations_kpis", flight_data.get_operations_data)

    logger.info("✓ 6 fuentes de datos aeronáuticas activas")

    # 3. Definir contexto operacional
    logger.info("[3/5] Estableciendo contexto operacional...")

    context = {
        "sector": "Aviation",
        "operation_type": "Airline Operations Center",
        "organization": "Sample Airlines",
        "priorities": [
            "Flight Safety",
            "On-Time Performance",
            "Passenger Experience",
            "Cost Efficiency",
            "Regulatory Compliance"
        ],
        "constraints": [
            "Limited maintenance slots",
            "Weather unpredictability",
            "Crew duty time limits",
            "Airport slot restrictions"
        ],
        "objectives": [
            "Maintain 95%+ on-time performance",
            "Zero safety incidents",
            "Minimize delays and cancellations",
            "Optimize fuel consumption",
            "Maximize aircraft utilization"
        ],
        "model": "llama3",
        "num_coas": 4
    }

    logger.info(f"✓ Organización: {context['organization']}")
    logger.info(f"✓ Tipo de operación: {context['operation_type']}")
    logger.info(f"✓ Prioridades: {len(context['priorities'])} definidas")

    # 4. Ejecutar ciclo OODA
    logger.info("\n[4/5] Ejecutando ciclo OODA completo...")
    logger.info("-"*80)

    start_time = datetime.utcnow()
    result = loop_manager.run_full_loop(context=context, dry_run=True)
    end_time = datetime.utcnow()

    # 5. Analizar y presentar resultados
    logger.info("\n[5/5] Analizando resultados...")
    logger.info("="*80)
    logger.info("RESULTADOS DEL ANÁLISIS OPERACIONAL")
    logger.info("="*80)

    summary = result['summary']

    # Situación General
    logger.info(f"\n📊 SITUACIÓN GENERAL")
    logger.info(f"   Loop ID: {result['loop_id']}")
    logger.info(f"   Timestamp: {end_time.isoformat()}")
    logger.info(f"   Duración: {result['duration_seconds']:.2f} segundos")
    logger.info(f"   Score General: {summary.get('overall_score', 0):.2f}%")

    # OBSERVE - Datos Recopilados
    observe = summary.get('observe', {})
    logger.info(f"\n🔍 OBSERVE - Recopilación de Datos")
    logger.info(f"   ├─ Fuentes activas: {observe.get('sources_collected', 0)}/6")
    logger.info(f"   ├─ Alertas detectadas: {observe.get('alerts', 0)}")
    logger.info(f"   ├─ Anomalías encontradas: {observe.get('anomalies', 0)}")
    logger.info(f"   └─ Calidad de datos: {observe.get('data_quality', 0):.1f}%")

    # ORIENT - Análisis Situacional
    orient = summary.get('orient', {})
    overall_status = orient.get('overall_status', 'unknown').upper()

    status_icons = {
        'CRITICAL': '🔴',
        'CAUTION': '🟡',
        'FAVORABLE': '🟢',
        'NORMAL': '🟢'
    }

    status_icon = status_icons.get(overall_status, '⚪')

    logger.info(f"\n🧭 ORIENT - Análisis Situacional")
    logger.info(f"   ├─ Estado Operacional: {status_icon} {overall_status}")
    logger.info(f"   ├─ Riesgos identificados: {orient.get('risks_identified', 0)}")
    logger.info(f"   │  └─ Alta severidad: {orient.get('high_severity_risks', 0)}")
    logger.info(f"   └─ Oportunidades: {orient.get('opportunities', 0)}")

    # Detalles de riesgos si existen
    if orient.get('high_severity_risks', 0) > 0:
        logger.info(f"\n   ⚠️  RIESGOS CRÍTICOS DETECTADOS:")
        # En un sistema real, aquí listarías los riesgos específicos
        logger.info(f"   • Requieren atención inmediata del AOC")
        logger.info(f"   • Activar protocolos de contingencia")

    # DECIDE - Cursos de Acción
    decide = summary.get('decide', {})
    logger.info(f"\n🎯 DECIDE - Cursos de Acción")
    logger.info(f"   ├─ COAs generados: {decide.get('coas_generated', 0)}")
    logger.info(f"   ├─ COA recomendado: {decide.get('recommended_coa', 'N/A')}")
    logger.info(f"   └─ Confianza: {decide.get('decision_confidence', 'N/A').upper()}")

    # ACT - Acciones Ejecutadas
    act = summary.get('act', {})
    actions_success_rate = 0
    if act.get('actions_planned', 0) > 0:
        actions_success_rate = (act.get('actions_completed', 0) / act.get('actions_planned', 0)) * 100

    logger.info(f"\n⚡ ACT - Ejecución de Acciones")
    logger.info(f"   ├─ Acciones planificadas: {act.get('actions_planned', 0)}")
    logger.info(f"   ├─ Acciones completadas: {act.get('actions_completed', 0)}")
    logger.info(f"   ├─ Acciones fallidas: {act.get('actions_failed', 0)}")
    logger.info(f"   ├─ Tasa de éxito: {actions_success_rate:.1f}%")
    logger.info(f"   └─ Estado: {act.get('execution_status', 'unknown').upper()}")

    # Recomendaciones para el AOC
    logger.info(f"\n📋 RECOMENDACIONES PARA EL AOC:")

    if orient.get('high_severity_risks', 0) > 0:
        logger.info(f"   1. ⚠️  ACCIÓN INMEDIATA: Atender riesgos críticos")
        logger.info(f"   2. 📞 Contactar: Safety Manager, Chief Pilot, Maintenance")
        logger.info(f"   3. 📊 Activar: Crisis Management Protocol")
    elif orient.get('risks_identified', 0) > 0:
        logger.info(f"   1. 👁️  MONITOREO: Vigilar evolución de riesgos identificados")
        logger.info(f"   2. 📋 Preparar: Planes de contingencia")
        logger.info(f"   3. 📞 Informar: Management sobre situación")
    else:
        logger.info(f"   1. ✅ NORMAL: Continuar operaciones estándar")
        logger.info(f"   2. 🔍 APROVECHAR: Explorar oportunidades de optimización")
        logger.info(f"   3. 📈 MEJORAR: Implementar mejoras identificadas")

    # Próximo ciclo OODA
    logger.info(f"\n🔄 PRÓXIMO CICLO OODA:")
    logger.info(f"   • Frecuencia recomendada: Cada 15-30 minutos en operaciones")
    logger.info(f"   • Próxima ejecución sugerida: {(end_time.timestamp() + 900):.0f}")
    logger.info(f"   • Modo: Real-time continuous monitoring")

    # Generar reporte táctico
    logger.info("\n" + "="*80)
    logger.info("REPORTE TÁCTICO COMPLETO")
    logger.info("="*80)

    report_gen = ReportGenerator()
    tactical_report = report_gen.generate_tactical_report(result)
    print("\n" + tactical_report)

    # Estadísticas del sistema
    logger.info("\n" + "="*80)
    logger.info("ESTADÍSTICAS DEL SISTEMA")
    logger.info("="*80)

    stats = loop_manager.get_loop_statistics()
    logger.info(f"\nTotal de ciclos OODA ejecutados: {stats.get('total_loops', 0)}")
    logger.info(f"Ciclos exitosos: {stats.get('successful_loops', 0)}")
    logger.info(f"Ciclos fallidos: {stats.get('failed_loops', 0)}")

    if stats.get('total_loops', 0) > 0:
        success_rate = (stats.get('successful_loops', 0) / stats.get('total_loops', 0)) * 100
        logger.info(f"Tasa de éxito: {success_rate:.1f}%")

    logger.info(f"\n" + "="*80)
    logger.info("ESCENARIO COMPLETADO")
    logger.info("="*80)

    # Retornar resultado para posible procesamiento adicional
    return result


def main():
    """Ejecutar escenario aeronáutico"""
    try:
        result = aviation_scenario()
        logger.info("\n✅ Escenario ejecutado exitosamente")
        return result
    except Exception as e:
        logger.error(f"\n❌ Error en escenario: {e}")
        raise


if __name__ == "__main__":
    main()
