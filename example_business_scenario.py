#!/usr/bin/env python3
"""
Escenario de Ejemplo: Análisis Estratégico Empresarial
Caso de uso: Executive Dashboard & Strategic Decision Making
"""
import logging
from ooda.loop_manager import OODALoopManager
from ai.ollama_client import OllamaClient
from data.sources import business_data
from reports.generator import ReportGenerator

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def business_scenario():
    """
    Escenario: Dashboard Ejecutivo para Toma de Decisiones Estratégicas

    Contexto:
    - Empresa mediana en sector tecnológico
    - Necesidad de monitoreo continuo de KPIs
    - Análisis de mercado y competencia
    - Gestión de recursos y proyectos
    - Toma de decisiones data-driven
    """

    logger.info("="*80)
    logger.info("ESCENARIO EMPRESARIAL: EXECUTIVE STRATEGIC DASHBOARD")
    logger.info("="*80)

    # 1. Inicializar sistema
    logger.info("\n[1/5] Inicializando sistema OODA para análisis empresarial...")

    ollama_client = OllamaClient()
    if not ollama_client.is_available():
        logger.warning("⚠️  Ollama no disponible - análisis básico sin IA avanzada")
        ollama_client = None

    loop_manager = OODALoopManager(ollama_client=ollama_client)

    # 2. Configurar fuentes de datos empresariales
    logger.info("[2/5] Configurando fuentes de datos empresariales...")

    loop_manager.register_data_source("kpi_dashboard", business_data.get_kpi_data)
    loop_manager.register_data_source("market_intelligence", business_data.get_market_data)
    loop_manager.register_data_source("resource_management", business_data.get_resource_data)
    loop_manager.register_data_source("project_portfolio", business_data.get_project_data)
    loop_manager.register_data_source("compliance_status", business_data.get_compliance_data)

    logger.info("✓ 5 fuentes de datos empresariales activas")

    # 3. Contexto estratégico
    logger.info("[3/5] Estableciendo contexto estratégico...")

    context = {
        "sector": "Technology",
        "operation_type": "Strategic Business Analysis",
        "company": "TechCorp Inc.",
        "priorities": [
            "Revenue Growth",
            "Market Share Expansion",
            "Operational Efficiency",
            "Customer Satisfaction",
            "Innovation"
        ],
        "constraints": [
            "Limited budget for Q4",
            "Competitive pressure",
            "Talent acquisition challenges",
            "Regulatory compliance"
        ],
        "objectives": [
            "Achieve 20% YoY revenue growth",
            "Maintain 85%+ customer retention",
            "Launch 3 new products",
            "Expand to 2 new markets",
            "Reduce operational costs by 10%"
        ],
        "model": "mistral",  # Usando Mistral para análisis empresarial
        "num_coas": 5
    }

    logger.info(f"✓ Empresa: {context['company']}")
    logger.info(f"✓ Sector: {context['sector']}")
    logger.info(f"✓ Objetivos estratégicos: {len(context['objectives'])}")

    # 4. Ejecutar análisis OODA
    logger.info("\n[4/5] Ejecutando análisis OODA estratégico...")
    logger.info("-"*80)

    result = loop_manager.run_full_loop(context=context, dry_run=True)

    # 5. Presentar resultados ejecutivos
    logger.info("\n[5/5] Generando insights ejecutivos...")
    logger.info("="*80)
    logger.info("DASHBOARD EJECUTIVO - ANÁLISIS OODA")
    logger.info("="*80)

    summary = result['summary']

    # KPIs Generales
    logger.info(f"\n📊 INDICADORES PRINCIPALES")
    logger.info(f"   Loop ID: {result['loop_id']}")
    logger.info(f"   Score de Salud: {summary.get('overall_score', 0):.2f}%")
    logger.info(f"   Tiempo de análisis: {result['duration_seconds']:.2f}s")

    # Análisis de Datos (OBSERVE)
    observe = summary.get('observe', {})
    data_quality = observe.get('data_quality', 0)

    quality_status = "🟢 EXCELENTE" if data_quality >= 90 else "🟡 ACEPTABLE" if data_quality >= 70 else "🔴 BAJA"

    logger.info(f"\n📈 CALIDAD DE DATOS")
    logger.info(f"   ├─ Fuentes integradas: {observe.get('sources_collected', 0)}/5")
    logger.info(f"   ├─ Calidad global: {quality_status} ({data_quality:.1f}%)")
    logger.info(f"   ├─ Alertas detectadas: {observe.get('alerts', 0)}")
    logger.info(f"   └─ Anomalías: {observe.get('anomalies', 0)}")

    # Análisis Situacional (ORIENT)
    orient = summary.get('orient', {})
    status = orient.get('overall_status', 'unknown').upper()

    logger.info(f"\n🎯 SITUACIÓN ESTRATÉGICA")
    logger.info(f"   Estado: {status}")
    logger.info(f"   ├─ Riesgos empresariales: {orient.get('risks_identified', 0)}")
    logger.info(f"   │  └─ Alta prioridad: {orient.get('high_severity_risks', 0)}")
    logger.info(f"   └─ Oportunidades de mercado: {orient.get('opportunities', 0)}")

    # Análisis por Área
    logger.info(f"\n💼 ANÁLISIS POR ÁREA DE NEGOCIO:")

    # Financiero
    logger.info(f"\n   FINANCIERO")
    if orient.get('risks_identified', 0) > 0:
        logger.info(f"   ├─ ⚠️  Atención requerida en métricas financieras")
        logger.info(f"   ├─ Sugerencia: Revisar revenue, costs, cash flow")
    else:
        logger.info(f"   ├─ ✅ Métricas financieras saludables")
    logger.info(f"   └─ Acción: Monitorear burn rate y runway")

    # Operacional
    logger.info(f"\n   OPERACIONAL")
    logger.info(f"   ├─ Eficiencia: Datos recopilados para análisis")
    logger.info(f"   ├─ Productividad: Evaluar contra benchmarks")
    logger.info(f"   └─ Calidad: Mantener estándares")

    # Clientes
    logger.info(f"\n   CLIENTES")
    logger.info(f"   ├─ Satisfacción: Analizar NPS y feedback")
    logger.info(f"   ├─ Retención: Monitorear churn rate")
    logger.info(f"   └─ Adquisición: Evaluar CAC vs LTV")

    # Estrategia y Decisión (DECIDE)
    decide = summary.get('decide', {})

    logger.info(f"\n🚀 CURSOS DE ACCIÓN ESTRATÉGICOS")
    logger.info(f"   ├─ Opciones evaluadas: {decide.get('coas_generated', 0)}")
    logger.info(f"   ├─ Recomendación principal: {decide.get('recommended_coa', 'N/A')}")
    logger.info(f"   └─ Nivel de confianza: {decide.get('decision_confidence', 'N/A').upper()}")

    # Matriz de Priorización
    logger.info(f"\n📋 MATRIZ DE PRIORIZACIÓN (Impacto vs Esfuerzo):")

    if orient.get('high_severity_risks', 0) > 0:
        logger.info(f"   1. 🔴 URGENTE: Mitigar riesgos de alta severidad")
        logger.info(f"      • Impacto: ALTO | Esfuerzo: MEDIO")
        logger.info(f"      • Timeline: Inmediato")

    if orient.get('opportunities', 0) > 2:
        logger.info(f"   2. 🟢 ALTA PRIORIDAD: Capitalizar oportunidades de mercado")
        logger.info(f"      • Impacto: ALTO | Esfuerzo: MEDIO")
        logger.info(f"      • Timeline: 1-3 meses")

    logger.info(f"   3. 🟡 MEDIA PRIORIDAD: Optimización operacional")
    logger.info(f"      • Impacto: MEDIO | Esfuerzo: BAJO")
    logger.info(f"      • Timeline: Continuo")

    # Ejecución (ACT)
    act = summary.get('act', {})

    logger.info(f"\n⚡ PLAN DE EJECUCIÓN")
    logger.info(f"   ├─ Iniciativas planificadas: {act.get('actions_planned', 0)}")
    logger.info(f"   ├─ En ejecución: {act.get('actions_completed', 0)}")
    logger.info(f"   └─ Estado: {act.get('execution_status', 'unknown').upper()}")

    # Recomendaciones Ejecutivas
    logger.info(f"\n📢 RECOMENDACIONES PARA COMITÉ EJECUTIVO:")

    if orient.get('high_severity_risks', 0) >= 2:
        logger.info(f"\n   🔴 NIVEL DE ALERTA: ALTO")
        logger.info(f"   ╔════════════════════════════════════════╗")
        logger.info(f"   ║  REUNIÓN EJECUTIVA REQUERIDA          ║")
        logger.info(f"   ║  Múltiples riesgos críticos detectados║")
        logger.info(f"   ╚════════════════════════════════════════╝")
        logger.info(f"\n   Acciones inmediatas:")
        logger.info(f"   1. Convocar crisis management team")
        logger.info(f"   2. Evaluar impacto en objetivos Q4")
        logger.info(f"   3. Activar planes de contingencia")
        logger.info(f"   4. Comunicar a stakeholders clave")

    elif orient.get('risks_identified', 0) > 0:
        logger.info(f"\n   🟡 NIVEL DE ALERTA: MEDIO")
        logger.info(f"   Acciones recomendadas:")
        logger.info(f"   1. Monitoreo activo de riesgos identificados")
        logger.info(f"   2. Preparar planes de mitigación")
        logger.info(f"   3. Revisar en próxima reunión de management")

    else:
        logger.info(f"\n   🟢 NIVEL DE ALERTA: NORMAL")
        logger.info(f"   Enfoque estratégico:")
        logger.info(f"   1. Mantener momentum en iniciativas actuales")
        logger.info(f"   2. Explorar oportunidades de crecimiento")
        logger.info(f"   3. Invertir en innovación y mejora continua")
        logger.info(f"   4. Fortalecer ventajas competitivas")

    # Próximos pasos
    logger.info(f"\n🔄 PRÓXIMOS PASOS:")
    logger.info(f"   • Frecuencia de análisis: Diario (automático)")
    logger.info(f"   • Review ejecutivo: Semanal")
    logger.info(f"   • Deep dive: Mensual con CFO/COO")
    logger.info(f"   • Board presentation: Trimestral")

    # Métricas de seguimiento
    logger.info(f"\n📊 MÉTRICAS CLAVE A MONITOREAR:")
    logger.info(f"   • Revenue vs Target: Diario")
    logger.info(f"   • Cash Runway: Semanal")
    logger.info(f"   • Customer Satisfaction: Mensual")
    logger.info(f"   • Project Delivery: Semanal")
    logger.info(f"   • Market Share: Trimestral")

    # Generar reporte ejecutivo
    logger.info("\n" + "="*80)
    logger.info("RESUMEN EJECUTIVO")
    logger.info("="*80)

    report_gen = ReportGenerator()
    executive_summary = report_gen.generate_executive_summary(result)
    print("\n" + executive_summary)

    logger.info("\n" + "="*80)
    logger.info("ANÁLISIS ESTRATÉGICO COMPLETADO")
    logger.info("="*80)

    return result


def main():
    """Ejecutar escenario empresarial"""
    try:
        result = business_scenario()
        logger.info("\n✅ Análisis estratégico ejecutado exitosamente")
        logger.info("\n💡 TIP: Integra este análisis en tu dashboard ejecutivo diario")
        return result
    except Exception as e:
        logger.error(f"\n❌ Error en análisis estratégico: {e}")
        raise


if __name__ == "__main__":
    main()
