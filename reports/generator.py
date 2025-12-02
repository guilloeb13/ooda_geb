"""
Generador de reportes OODA
"""
from typing import Dict, Any, Optional
from datetime import datetime
import json


class ReportGenerator:
    """Generador de reportes del sistema OODA"""

    def generate_tactical_report(self, loop_result: Dict[str, Any]) -> str:
        """Genera informe táctico OODA"""
        summary = loop_result.get("summary", {})

        report = f"""
{'='*70}
INFORME TÁCTICO OODA
{'='*70}

IDENTIFICACIÓN
  Loop ID:     {loop_result.get('loop_id', 'N/A')}
  Fecha/Hora:  {loop_result.get('end_time', 'N/A')}
  Duración:    {loop_result.get('duration_seconds', 0):.2f} segundos
  Estado:      {loop_result.get('status', 'unknown').upper()}
  Score:       {summary.get('overall_score', 0):.2f}%

{'='*70}
FASE 1: OBSERVE
{'='*70}
  Fuentes recopiladas:  {summary.get('observe', {}).get('sources_collected', 0)}
  Alertas detectadas:   {summary.get('observe', {}).get('alerts', 0)}
  Anomalías:            {summary.get('observe', {}).get('anomalies', 0)}
  Calidad de datos:     {summary.get('observe', {}).get('data_quality', 0):.1f}%

{'='*70}
FASE 2: ORIENT
{'='*70}
  Riesgos identificados:        {summary.get('orient', {}).get('risks_identified', 0)}
  Riesgos alta severidad:       {summary.get('orient', {}).get('high_severity_risks', 0)}
  Oportunidades detectadas:     {summary.get('orient', {}).get('opportunities', 0)}
  Estado situacional:           {summary.get('orient', {}).get('overall_status', 'N/A').upper()}

{'='*70}
FASE 3: DECIDE
{'='*70}
  COAs generados:       {summary.get('decide', {}).get('coas_generated', 0)}
  COA recomendado:      {summary.get('decide', {}).get('recommended_coa', 'N/A')}
  Confianza decisión:   {summary.get('decide', {}).get('decision_confidence', 'N/A').upper()}

{'='*70}
FASE 4: ACT
{'='*70}
  Acciones planificadas:  {summary.get('act', {}).get('actions_planned', 0)}
  Acciones completadas:   {summary.get('act', {}).get('actions_completed', 0)}
  Acciones fallidas:      {summary.get('act', {}).get('actions_failed', 0)}
  Estado ejecución:       {summary.get('act', {}).get('execution_status', 'N/A').upper()}

{'='*70}
CONCLUSIONES
{'='*70}
  Ciclo OODA completado {'EXITOSAMENTE' if loop_result.get('success') else 'CON ERRORES'}
  Score general: {summary.get('overall_score', 0):.2f}%

{'='*70}
"""
        return report.strip()

    def generate_executive_summary(self, loop_result: Dict[str, Any]) -> str:
        """Genera resumen ejecutivo"""
        summary = loop_result.get("summary", {})

        report = f"""
RESUMEN EJECUTIVO - CICLO OODA {loop_result.get('loop_id', 'N/A')}
{'='*70}

SITUACIÓN GENERAL
  Estado: {summary.get('orient', {}).get('overall_status', 'N/A').upper()}
  Riesgos críticos: {summary.get('orient', {}).get('high_severity_risks', 0)}
  Oportunidades: {summary.get('orient', {}).get('opportunities', 0)}

DECISIÓN RECOMENDADA
  COA: {summary.get('decide', {}).get('recommended_coa', 'N/A')}

ACCIONES EJECUTADAS
  Total: {summary.get('act', {}).get('actions_completed', 0)}/{summary.get('act', {}).get('actions_planned', 0)}

RECOMENDACIÓN
  {'Continuar monitoreo normal' if summary.get('orient', {}).get('high_severity_risks', 0) == 0 else 'Atención inmediata requerida'}
"""
        return report.strip()

    def generate_json_report(self, loop_result: Dict[str, Any]) -> str:
        """Genera reporte en formato JSON"""
        return json.dumps(loop_result, indent=2, ensure_ascii=False)
