"""
OODA Loop Manager - Orquestador del ciclo OODA completo
Coordina las cuatro fases: Observe -> Orient -> Decide -> Act
"""
import logging
from typing import Dict, Any, Optional
from datetime import datetime
import json

from ooda.observe import ObserveAgent
from ooda.orient import OrientAgent
from ooda.decide import DecideAgent
from ooda.act import ActAgent

logger = logging.getLogger(__name__)


class OODALoopManager:
    """
    Gestor del ciclo OODA completo.
    Coordina la ejecución de las cuatro fases en secuencia.
    """

    def __init__(
        self,
        ollama_client=None,
        rules_engine=None,
        database=None
    ):
        """
        Inicializa el Loop Manager

        Args:
            ollama_client: Cliente de Ollama para IA
            rules_engine: Motor de reglas de negocio
            database: Conexión a base de datos para persistencia
        """
        self.ollama_client = ollama_client
        self.rules_engine = rules_engine
        self.database = database

        # Inicializar agentes
        self.observe_agent = ObserveAgent(ollama_client=ollama_client)
        self.orient_agent = OrientAgent(
            ollama_client=ollama_client,
            rules_engine=rules_engine
        )
        self.decide_agent = DecideAgent(ollama_client=ollama_client)
        self.act_agent = ActAgent(ollama_client=ollama_client)

        # Estado del loop
        self.loop_history = []
        self.current_loop = None
        self.loop_count = 0

        logger.info("OODALoopManager inicializado")

    def run_full_loop(
        self,
        context: Optional[Dict[str, Any]] = None,
        dry_run: bool = False
    ) -> Dict[str, Any]:
        """
        Ejecuta un ciclo OODA completo

        Args:
            context: Contexto de ejecución
            dry_run: Si True, simula la ejecución sin ejecutar acciones reales

        Returns:
            Resultados del ciclo completo
        """
        self.loop_count += 1
        loop_id = f"LOOP-{self.loop_count:04d}"

        logger.info(f"{'='*60}")
        logger.info(f"INICIANDO CICLO OODA {loop_id}")
        logger.info(f"{'='*60}")

        start_time = datetime.utcnow()

        loop_result = {
            "loop_id": loop_id,
            "start_time": start_time.isoformat(),
            "context": context or {},
            "dry_run": dry_run,
            "phases": {}
        }

        try:
            # FASE 1: OBSERVE
            logger.info(f"\n{'='*60}")
            logger.info("FASE 1/4: OBSERVE")
            logger.info(f"{'='*60}")

            observe_result = self.observe_agent.execute(context)
            loop_result["phases"]["observe"] = observe_result

            if not observe_result.get("ready_for_orient"):
                raise Exception("Fase OBSERVE no completada exitosamente")

            # FASE 2: ORIENT
            logger.info(f"\n{'='*60}")
            logger.info("FASE 2/4: ORIENT")
            logger.info(f"{'='*60}")

            orient_result = self.orient_agent.execute(observe_result, context)
            loop_result["phases"]["orient"] = orient_result

            if not orient_result.get("ready_for_decide"):
                raise Exception("Fase ORIENT no completada exitosamente")

            # FASE 3: DECIDE
            logger.info(f"\n{'='*60}")
            logger.info("FASE 3/4: DECIDE")
            logger.info(f"{'='*60}")

            decide_result = self.decide_agent.execute(orient_result, context)
            loop_result["phases"]["decide"] = decide_result

            if not decide_result.get("ready_for_act"):
                raise Exception("Fase DECIDE no completada exitosamente")

            # FASE 4: ACT
            logger.info(f"\n{'='*60}")
            logger.info("FASE 4/4: ACT")
            logger.info(f"{'='*60}")

            act_result = self.act_agent.execute(decide_result, context, dry_run)
            loop_result["phases"]["act"] = act_result

            # Marcar como completado
            loop_result["status"] = "completed"
            loop_result["success"] = act_result.get("completed", False)

        except Exception as e:
            logger.error(f"Error durante ciclo OODA: {e}")
            loop_result["status"] = "failed"
            loop_result["error"] = str(e)
            loop_result["success"] = False

        # Finalizar loop
        end_time = datetime.utcnow()
        loop_result["end_time"] = end_time.isoformat()
        loop_result["duration_seconds"] = (end_time - start_time).total_seconds()

        # Generar resumen
        loop_result["summary"] = self._generate_loop_summary(loop_result)

        # Guardar en historial
        self.loop_history.append(loop_result)
        self.current_loop = loop_result

        # Persistir en base de datos si está disponible
        if self.database:
            self._save_to_database(loop_result)

        logger.info(f"\n{'='*60}")
        logger.info(f"CICLO OODA {loop_id} COMPLETADO")
        logger.info(f"Estado: {loop_result['status']}")
        logger.info(f"Duración: {loop_result['duration_seconds']:.2f} segundos")
        logger.info(f"{'='*60}\n")

        return loop_result

    def run_phase(
        self,
        phase: str,
        input_data: Optional[Dict[str, Any]] = None,
        context: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Ejecuta una fase individual del ciclo OODA

        Args:
            phase: Nombre de la fase (observe, orient, decide, act)
            input_data: Datos de entrada para la fase
            context: Contexto adicional

        Returns:
            Resultado de la fase
        """
        phase = phase.lower()

        logger.info(f"Ejecutando fase individual: {phase.upper()}")

        if phase == "observe":
            return self.observe_agent.execute(context)

        elif phase == "orient":
            if not input_data:
                raise ValueError("Orient requiere datos de OBSERVE")
            return self.orient_agent.execute(input_data, context)

        elif phase == "decide":
            if not input_data:
                raise ValueError("Decide requiere datos de ORIENT")
            return self.decide_agent.execute(input_data, context)

        elif phase == "act":
            if not input_data:
                raise ValueError("Act requiere datos de DECIDE")
            dry_run = context.get("dry_run", False) if context else False
            return self.act_agent.execute(input_data, context, dry_run)

        else:
            raise ValueError(f"Fase desconocida: {phase}")

    def _generate_loop_summary(self, loop_result: Dict[str, Any]) -> Dict[str, Any]:
        """Genera resumen del ciclo OODA"""
        phases = loop_result.get("phases", {})

        summary = {
            "loop_id": loop_result.get("loop_id"),
            "status": loop_result.get("status"),
            "duration_seconds": loop_result.get("duration_seconds", 0),
            "phases_completed": list(phases.keys()),
            "dry_run": loop_result.get("dry_run", False)
        }

        # Resumen de OBSERVE
        if "observe" in phases:
            observe = phases["observe"]
            summary["observe"] = {
                "sources_collected": observe.get("summary", {}).get("successful_sources", 0),
                "alerts": observe.get("summary", {}).get("total_alerts", 0),
                "anomalies": observe.get("summary", {}).get("total_anomalies", 0),
                "data_quality": observe.get("summary", {}).get("data_quality", 0)
            }

        # Resumen de ORIENT
        if "orient" in phases:
            orient = phases["orient"]
            summary["orient"] = {
                "risks_identified": orient.get("summary", {}).get("total_risks", 0),
                "high_severity_risks": orient.get("summary", {}).get("high_severity_risks", 0),
                "opportunities": orient.get("summary", {}).get("total_opportunities", 0),
                "overall_status": orient.get("situational_awareness", {}).get("overall_status", "unknown")
            }

        # Resumen de DECIDE
        if "decide" in phases:
            decide = phases["decide"]
            summary["decide"] = {
                "coas_generated": decide.get("summary", {}).get("total_coas_evaluated", 0),
                "recommended_coa": decide.get("summary", {}).get("recommended_coa_id", "N/A"),
                "decision_confidence": decide.get("summary", {}).get("decision_confidence", "unknown")
            }

        # Resumen de ACT
        if "act" in phases:
            act = phases["act"]
            summary["act"] = {
                "actions_planned": act.get("summary", {}).get("total_actions", 0),
                "actions_completed": act.get("summary", {}).get("actions_completed", 0),
                "actions_failed": act.get("summary", {}).get("actions_failed", 0),
                "execution_status": act.get("summary", {}).get("overall_status", "unknown")
            }

        # Calcular score general del loop
        summary["overall_score"] = self._calculate_loop_score(summary)

        return summary

    def _calculate_loop_score(self, summary: Dict[str, Any]) -> float:
        """Calcula un score general del ciclo OODA"""
        score = 0.0
        max_score = 100.0

        # Puntos por calidad de datos (25 puntos)
        if "observe" in summary:
            data_quality = summary["observe"].get("data_quality", 0)
            score += (data_quality / 100) * 25

        # Puntos por identificación de problemas (25 puntos)
        if "orient" in summary:
            risks = summary["orient"].get("risks_identified", 0)
            opps = summary["orient"].get("opportunities", 0)
            if risks > 0 or opps > 0:
                score += 25
            else:
                score += 15  # Puntos parciales si no hay problemas

        # Puntos por generación de COAs (25 puntos)
        if "decide" in summary:
            coas = summary["decide"].get("coas_generated", 0)
            if coas >= 3:
                score += 25
            else:
                score += (coas / 3) * 25

        # Puntos por ejecución exitosa (25 puntos)
        if "act" in summary:
            planned = summary["act"].get("actions_planned", 0)
            completed = summary["act"].get("actions_completed", 0)
            if planned > 0:
                success_rate = completed / planned
                score += success_rate * 25

        return round((score / max_score) * 100, 2)

    def _save_to_database(self, loop_result: Dict[str, Any]):
        """Guarda el resultado del loop en la base de datos"""
        try:
            if hasattr(self.database, 'save_loop_result'):
                self.database.save_loop_result(loop_result)
                logger.info(f"Loop {loop_result['loop_id']} guardado en base de datos")
        except Exception as e:
            logger.error(f"Error guardando loop en base de datos: {e}")

    def get_current_loop(self) -> Optional[Dict[str, Any]]:
        """Retorna el ciclo actual"""
        return self.current_loop

    def get_loop_history(self, limit: int = 10) -> list:
        """
        Retorna historial de ciclos OODA

        Args:
            limit: Número máximo de ciclos a retornar

        Returns:
            Lista de ciclos
        """
        return self.loop_history[-limit:]

    def get_loop_statistics(self) -> Dict[str, Any]:
        """
        Genera estadísticas de todos los ciclos ejecutados

        Returns:
            Estadísticas agregadas
        """
        if not self.loop_history:
            return {
                "total_loops": 0,
                "message": "No hay ciclos ejecutados"
            }

        stats = {
            "total_loops": len(self.loop_history),
            "successful_loops": len([l for l in self.loop_history if l.get("success")]),
            "failed_loops": len([l for l in self.loop_history if not l.get("success")]),
            "average_duration": sum(l.get("duration_seconds", 0) for l in self.loop_history) / len(self.loop_history),
            "average_score": sum(l.get("summary", {}).get("overall_score", 0) for l in self.loop_history) / len(self.loop_history)
        }

        # Estadísticas agregadas por fase
        total_risks = sum(
            l.get("summary", {}).get("orient", {}).get("risks_identified", 0)
            for l in self.loop_history
        )

        total_opportunities = sum(
            l.get("summary", {}).get("orient", {}).get("opportunities", 0)
            for l in self.loop_history
        )

        total_actions = sum(
            l.get("summary", {}).get("act", {}).get("actions_completed", 0)
            for l in self.loop_history
        )

        stats["aggregated"] = {
            "total_risks_identified": total_risks,
            "total_opportunities_identified": total_opportunities,
            "total_actions_executed": total_actions
        }

        return stats

    def register_data_source(self, source_name: str, source_callable):
        """
        Registra una fuente de datos en el agente Observe

        Args:
            source_name: Nombre de la fuente
            source_callable: Función que retorna los datos
        """
        self.observe_agent.register_data_source(source_name, source_callable)

    def register_action_handler(self, action_type, handler):
        """
        Registra un handler de acción en el agente Act

        Args:
            action_type: Tipo de acción
            handler: Función que ejecuta la acción
        """
        self.act_agent.register_action_handler(action_type, handler)

    def set_historical_context(self, historical_data: Dict[str, Any]):
        """
        Establece contexto histórico para el agente Orient

        Args:
            historical_data: Datos históricos
        """
        self.orient_agent.add_historical_context(historical_data)

    def reset(self):
        """Reinicia el estado del Loop Manager"""
        logger.info("Reiniciando OODALoopManager")

        self.loop_count = 0
        self.loop_history = []
        self.current_loop = None

        # Reiniciar agentes
        self.observe_agent = ObserveAgent(ollama_client=self.ollama_client)
        self.orient_agent = OrientAgent(
            ollama_client=self.ollama_client,
            rules_engine=self.rules_engine
        )
        self.decide_agent = DecideAgent(ollama_client=self.ollama_client)
        self.act_agent = ActAgent(ollama_client=self.ollama_client)

        logger.info("OODALoopManager reiniciado")

    def export_loop_results(
        self,
        loop_id: Optional[str] = None,
        format: str = "json"
    ) -> str:
        """
        Exporta resultados de un ciclo OODA

        Args:
            loop_id: ID del loop a exportar (None = último loop)
            format: Formato de exportación (json, summary)

        Returns:
            String con los resultados exportados
        """
        if loop_id:
            loop_result = next((l for l in self.loop_history if l.get("loop_id") == loop_id), None)
            if not loop_result:
                return json.dumps({"error": f"Loop {loop_id} no encontrado"})
        else:
            loop_result = self.current_loop

        if not loop_result:
            return json.dumps({"error": "No hay loops disponibles"})

        if format == "json":
            return json.dumps(loop_result, indent=2, ensure_ascii=False)

        elif format == "summary":
            summary = loop_result.get("summary", {})
            output = f"""
{'='*60}
RESUMEN CICLO OODA: {loop_result.get('loop_id')}
{'='*60}

Estado: {loop_result.get('status')}
Duración: {loop_result.get('duration_seconds', 0):.2f} segundos
Score General: {summary.get('overall_score', 0):.2f}%

OBSERVE:
  - Fuentes recopiladas: {summary.get('observe', {}).get('sources_collected', 0)}
  - Alertas: {summary.get('observe', {}).get('alerts', 0)}
  - Anomalías: {summary.get('observe', {}).get('anomalies', 0)}
  - Calidad de datos: {summary.get('observe', {}).get('data_quality', 0):.1f}%

ORIENT:
  - Riesgos identificados: {summary.get('orient', {}).get('risks_identified', 0)}
  - Riesgos alta severidad: {summary.get('orient', {}).get('high_severity_risks', 0)}
  - Oportunidades: {summary.get('orient', {}).get('opportunities', 0)}
  - Estado general: {summary.get('orient', {}).get('overall_status', 'N/A')}

DECIDE:
  - COAs generados: {summary.get('decide', {}).get('coas_generated', 0)}
  - COA recomendado: {summary.get('decide', {}).get('recommended_coa', 'N/A')}
  - Confianza: {summary.get('decide', {}).get('decision_confidence', 'N/A')}

ACT:
  - Acciones planificadas: {summary.get('act', {}).get('actions_planned', 0)}
  - Acciones completadas: {summary.get('act', {}).get('actions_completed', 0)}
  - Acciones fallidas: {summary.get('act', {}).get('actions_failed', 0)}
  - Estado ejecución: {summary.get('act', {}).get('execution_status', 'N/A')}

{'='*60}
"""
            return output.strip()

        else:
            return json.dumps({"error": f"Formato {format} no soportado"})
