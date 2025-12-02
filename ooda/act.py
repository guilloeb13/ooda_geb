"""
Agente ACT - Cuarta fase del ciclo OODA
Responsable de ejecutar acciones y monitorear resultados
"""
import logging
from typing import Dict, Any, List, Optional, Callable
from datetime import datetime
import json
from enum import Enum

logger = logging.getLogger(__name__)


class ActionType(Enum):
    """Tipos de acciones disponibles"""
    ALERT = "alert"
    COMMAND = "command"
    CONFIGURATION = "configuration"
    COMMUNICATION = "communication"
    MAINTENANCE = "maintenance"
    ROUTE_CHANGE = "route_change"
    RESOURCE_ALLOCATION = "resource_allocation"
    ESCALATION = "escalation"
    MONITORING = "monitoring"


class ActionStatus(Enum):
    """Estados de ejecución de acciones"""
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"
    ROLLED_BACK = "rolled_back"


class ActAgent:
    """
    Agente responsable de la fase ACT del ciclo OODA.
    Ejecuta acciones y monitorea resultados.
    """

    def __init__(self, ollama_client=None):
        """
        Inicializa el agente Act

        Args:
            ollama_client: Cliente de Ollama para análisis IA
        """
        self.ollama_client = ollama_client
        self.action_handlers = {}
        self.executions = []
        self.action_log = []
        logger.info("ActAgent inicializado")

    def register_action_handler(
        self,
        action_type: ActionType,
        handler: Callable[[Dict[str, Any]], Dict[str, Any]]
    ):
        """
        Registra un handler para un tipo de acción

        Args:
            action_type: Tipo de acción
            handler: Función que ejecuta la acción
        """
        self.action_handlers[action_type.value] = handler
        logger.info(f"Handler registrado para acción: {action_type.value}")

    def generate_execution_plan(
        self,
        decision: Dict[str, Any],
        context: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Genera plan de ejecución detallado

        Args:
            decision: Resultados de la fase DECIDE
            context: Contexto adicional

        Returns:
            Plan de ejecución estructurado
        """
        logger.info("Generando plan de ejecución")

        recommended_coa = decision.get("recommendation", {}).get("recommended_coa")

        if not recommended_coa:
            logger.error("No hay COA recomendado para ejecutar")
            return {
                "error": "No recommended COA found",
                "execution_plan": None
            }

        # Generar acciones basadas en el tipo de COA
        actions = self._generate_actions_from_coa(recommended_coa, context)

        # Definir checkpoints
        checkpoints = self._generate_checkpoints(actions)

        # Configurar monitoreo
        monitoring_config = self._generate_monitoring_config(recommended_coa)

        # Plan de feedback
        feedback_config = self._generate_feedback_config(recommended_coa)

        execution_plan = {
            "plan_id": f"PLAN-{datetime.utcnow().strftime('%Y%m%d%H%M%S')}",
            "timestamp": datetime.utcnow().isoformat(),
            "coa_id": recommended_coa.get("coa_id", "N/A"),
            "coa_name": recommended_coa.get("name", "N/A"),
            "actions": actions,
            "checkpoints": checkpoints,
            "monitoring": monitoring_config,
            "feedback_loop": feedback_config,
            "rollback_enabled": True,
            "estimated_duration": self._estimate_total_duration(actions),
            "resources_allocated": recommended_coa.get("resources_required", [])
        }

        logger.info(f"Plan de ejecución generado con {len(actions)} acciones")

        return execution_plan

    def _generate_actions_from_coa(
        self,
        coa: Dict[str, Any],
        context: Optional[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:
        """Genera acciones específicas basadas en el COA"""
        actions = []
        coa_type = coa.get("type", "balanced")
        coa_name = coa.get("name", "")

        # Acciones basadas en el tipo de COA
        if coa_type == "reactive" or "riesgo" in coa_name.lower():
            # Acciones para mitigación de riesgos
            actions.extend([
                {
                    "action_id": f"ACT-{len(actions)+1:03d}",
                    "description": "Emitir alertas a personal relevante sobre riesgos identificados",
                    "type": ActionType.ALERT.value,
                    "priority": "Alta",
                    "sequence": 1,
                    "responsible": "Sistema Automático",
                    "estimated_duration": "5 minutos",
                    "success_criteria": ["Alertas entregadas", "Confirmación de recepción"],
                    "rollback_plan": "Cancelar alertas y notificar falsa alarma",
                    "parameters": {
                        "alert_level": "high",
                        "recipients": ["operations", "safety", "management"],
                        "message": "Riesgos críticos detectados por sistema OODA"
                    }
                },
                {
                    "action_id": f"ACT-{len(actions)+2:03d}",
                    "description": "Activar procedimientos de respuesta a riesgos",
                    "type": ActionType.COMMAND.value,
                    "priority": "Alta",
                    "sequence": 2,
                    "responsible": "Operador Designado",
                    "estimated_duration": "30 minutos",
                    "success_criteria": ["Procedimientos iniciados", "Equipo movilizado"],
                    "rollback_plan": "Desactivar procedimientos de emergencia",
                    "parameters": {
                        "procedure": "risk_mitigation",
                        "teams": ["technical", "operations"]
                    }
                }
            ])

        elif coa_type == "proactive" or "oportunidad" in coa_name.lower():
            # Acciones para aprovechar oportunidades
            actions.extend([
                {
                    "action_id": f"ACT-{len(actions)+1:03d}",
                    "description": "Notificar oportunidades detectadas a stakeholders",
                    "type": ActionType.COMMUNICATION.value,
                    "priority": "Media",
                    "sequence": 1,
                    "responsible": "Sistema Automático",
                    "estimated_duration": "10 minutos",
                    "success_criteria": ["Notificaciones enviadas", "Registro en sistema"],
                    "rollback_plan": "N/A - Solo informativo",
                    "parameters": {
                        "recipients": ["management", "planning"],
                        "message": "Oportunidades de optimización identificadas"
                    }
                },
                {
                    "action_id": f"ACT-{len(actions)+2:03d}",
                    "description": "Iniciar análisis de viabilidad de mejoras propuestas",
                    "type": ActionType.COMMAND.value,
                    "priority": "Media",
                    "sequence": 2,
                    "responsible": "Equipo de Mejora Continua",
                    "estimated_duration": "2 horas",
                    "success_criteria": ["Análisis completado", "Informe generado"],
                    "rollback_plan": "Suspender análisis y archivar propuestas",
                    "parameters": {
                        "analysis_type": "feasibility_study",
                        "scope": "optimization_opportunities"
                    }
                }
            ])

        elif coa_type == "monitoring":
            # Acciones de monitoreo
            actions.extend([
                {
                    "action_id": f"ACT-{len(actions)+1:03d}",
                    "description": "Activar monitoreo reforzado de sistemas críticos",
                    "type": ActionType.MONITORING.value,
                    "priority": "Media",
                    "sequence": 1,
                    "responsible": "Sistema Automático",
                    "estimated_duration": "Continuo",
                    "success_criteria": ["Monitoreo activo", "Dashboards actualizados"],
                    "rollback_plan": "Revertir a nivel de monitoreo estándar",
                    "parameters": {
                        "monitoring_level": "enhanced",
                        "frequency": "real-time",
                        "thresholds": "tightened"
                    }
                }
            ])

        else:
            # Acciones balanceadas (por defecto)
            actions.extend([
                {
                    "action_id": f"ACT-{len(actions)+1:03d}",
                    "description": "Evaluar y priorizar acciones de mitigación y optimización",
                    "type": ActionType.COMMAND.value,
                    "priority": "Alta",
                    "sequence": 1,
                    "responsible": "Coordinador OODA",
                    "estimated_duration": "15 minutos",
                    "success_criteria": ["Priorización completada", "Recursos asignados"],
                    "rollback_plan": "Cancelar asignaciones y reiniciar evaluación",
                    "parameters": {
                        "evaluation_criteria": ["impact", "urgency", "resources"]
                    }
                },
                {
                    "action_id": f"ACT-{len(actions)+2:03d}",
                    "description": "Ejecutar acciones priorizadas en orden de criticidad",
                    "type": ActionType.COMMAND.value,
                    "priority": "Alta",
                    "sequence": 2,
                    "responsible": "Equipos Asignados",
                    "estimated_duration": "Variable",
                    "success_criteria": ["Acciones completadas", "Resultados documentados"],
                    "rollback_plan": "Deshacer cambios según plan de rollback específico",
                    "parameters": {
                        "execution_mode": "sequential",
                        "tracking": "enabled"
                    }
                }
            ])

        # Acción final: Reportar resultados
        actions.append({
            "action_id": f"ACT-{len(actions)+1:03d}",
            "description": "Generar y distribuir reporte de acciones ejecutadas",
            "type": ActionType.COMMUNICATION.value,
            "priority": "Baja",
            "sequence": len(actions) + 1,
            "responsible": "Sistema Automático",
            "estimated_duration": "5 minutos",
            "success_criteria": ["Reporte generado", "Stakeholders notificados"],
            "rollback_plan": "N/A",
            "parameters": {
                "report_type": "execution_summary",
                "distribution": "all_stakeholders"
            }
        })

        return actions

    def _generate_checkpoints(self, actions: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Genera checkpoints para validación"""
        checkpoints = []

        # Checkpoint después de cada acción de alta prioridad
        high_priority_actions = [a for a in actions if a.get("priority") == "Alta"]

        for i, action in enumerate(high_priority_actions):
            checkpoint = {
                "checkpoint_id": f"CP-{i+1:02d}",
                "after_action": action.get("action_id"),
                "validation": f"Verificar éxito de: {action.get('description')}",
                "abort_conditions": [
                    "Falla crítica en la ejecución",
                    "Recursos no disponibles",
                    "Condiciones operacionales cambiaron significativamente"
                ],
                "escalation_required": action.get("priority") == "Alta"
            }
            checkpoints.append(checkpoint)

        # Checkpoint final
        checkpoints.append({
            "checkpoint_id": f"CP-FINAL",
            "after_action": actions[-1].get("action_id") if actions else "N/A",
            "validation": "Verificar que todos los objetivos del COA fueron alcanzados",
            "abort_conditions": [
                "Objetivos principales no cumplidos"
            ],
            "escalation_required": True
        })

        return checkpoints

    def _generate_monitoring_config(self, coa: Dict[str, Any]) -> Dict[str, Any]:
        """Genera configuración de monitoreo"""
        kpis = coa.get("kpis", [])

        return {
            "kpis_to_track": kpis if kpis else [
                "Tiempo de ejecución",
                "Tasa de éxito de acciones",
                "Impacto operacional"
            ],
            "alert_thresholds": {
                "execution_time_exceeded": "120%",
                "failure_rate": "> 20%",
                "resource_utilization": "> 90%"
            },
            "reporting_frequency": "Cada 15 minutos durante ejecución",
            "dashboard_update": "Real-time",
            "notification_channels": ["email", "sms", "dashboard"]
        }

    def _generate_feedback_config(self, coa: Dict[str, Any]) -> Dict[str, Any]:
        """Genera configuración del feedback loop"""
        return {
            "metrics_to_collect": [
                "Tiempo de ejecución real vs estimado",
                "Recursos consumidos vs planificados",
                "Efectividad de cada acción",
                "Problemas encontrados",
                "Lecciones aprendidas"
            ],
            "lessons_learned": "Capturar para próximo ciclo OODA",
            "success_indicators": [
                "Objetivos del COA alcanzados",
                "Sin incidentes durante ejecución",
                "Impacto positivo medible"
            ],
            "feedback_recipients": [
                "OODA Loop Manager",
                "Historical Data Store",
                "Lessons Learned Database"
            ]
        }

    def _estimate_total_duration(self, actions: List[Dict[str, Any]]) -> str:
        """Estima duración total del plan"""
        # Simplificación: sumar duraciones estimadas
        # En realidad dependerá de si son secuenciales o paralelas
        total_minutes = 0

        for action in actions:
            duration = action.get("estimated_duration", "")
            if "minuto" in duration.lower():
                try:
                    total_minutes += int(duration.split()[0])
                except:
                    total_minutes += 15
            elif "hora" in duration.lower():
                try:
                    total_minutes += int(duration.split()[0]) * 60
                except:
                    total_minutes += 60

        if total_minutes < 60:
            return f"{total_minutes} minutos"
        else:
            hours = total_minutes // 60
            minutes = total_minutes % 60
            return f"{hours}h {minutes}min"

    def execute_plan(
        self,
        execution_plan: Dict[str, Any],
        dry_run: bool = False
    ) -> Dict[str, Any]:
        """
        Ejecuta el plan de acciones

        Args:
            execution_plan: Plan de ejecución
            dry_run: Si True, simula la ejecución sin ejecutar realmente

        Returns:
            Resultados de la ejecución
        """
        logger.info(f"Ejecutando plan: {execution_plan.get('plan_id')} (dry_run={dry_run})")

        actions = execution_plan.get("actions", [])
        checkpoints = execution_plan.get("checkpoints", [])

        execution_results = {
            "plan_id": execution_plan.get("plan_id"),
            "start_time": datetime.utcnow().isoformat(),
            "dry_run": dry_run,
            "actions_executed": [],
            "checkpoints_passed": [],
            "status": "in_progress"
        }

        try:
            # Ejecutar acciones secuencialmente
            for action in sorted(actions, key=lambda a: a.get("sequence", 999)):
                logger.info(f"Ejecutando acción: {action.get('action_id')}")

                action_result = self._execute_action(action, dry_run)
                execution_results["actions_executed"].append(action_result)

                # Verificar si hay checkpoint después de esta acción
                checkpoint = next(
                    (cp for cp in checkpoints if cp.get("after_action") == action.get("action_id")),
                    None
                )

                if checkpoint:
                    checkpoint_result = self._validate_checkpoint(
                        checkpoint,
                        action_result,
                        dry_run
                    )
                    execution_results["checkpoints_passed"].append(checkpoint_result)

                    # Si el checkpoint falla, abortar
                    if not checkpoint_result.get("passed"):
                        logger.warning(f"Checkpoint {checkpoint.get('checkpoint_id')} falló")
                        execution_results["status"] = "aborted"
                        execution_results["abort_reason"] = checkpoint_result.get("reason")
                        break

            # Si llegamos aquí sin abortar, ejecución exitosa
            if execution_results["status"] != "aborted":
                execution_results["status"] = "completed"

        except Exception as e:
            logger.error(f"Error durante ejecución del plan: {e}")
            execution_results["status"] = "failed"
            execution_results["error"] = str(e)

        execution_results["end_time"] = datetime.utcnow().isoformat()

        logger.info(f"Ejecución completada con estado: {execution_results['status']}")

        return execution_results

    def _execute_action(
        self,
        action: Dict[str, Any],
        dry_run: bool
    ) -> Dict[str, Any]:
        """Ejecuta una acción individual"""
        action_id = action.get("action_id")
        action_type = action.get("type")

        result = {
            "action_id": action_id,
            "type": action_type,
            "start_time": datetime.utcnow().isoformat(),
            "dry_run": dry_run
        }

        try:
            if dry_run:
                # Modo simulación
                result["status"] = ActionStatus.COMPLETED.value
                result["output"] = f"[SIMULADO] Acción {action_id} ejecutada exitosamente"
                result["success"] = True
            else:
                # Ejecución real
                if action_type in self.action_handlers:
                    handler = self.action_handlers[action_type]
                    handler_result = handler(action)
                    result["status"] = ActionStatus.COMPLETED.value
                    result["output"] = handler_result
                    result["success"] = True
                else:
                    # No hay handler registrado, simular
                    logger.warning(f"No hay handler para tipo de acción: {action_type}")
                    result["status"] = ActionStatus.COMPLETED.value
                    result["output"] = f"[SIN HANDLER] Acción {action_id} marcada como completada"
                    result["success"] = True

        except Exception as e:
            logger.error(f"Error ejecutando acción {action_id}: {e}")
            result["status"] = ActionStatus.FAILED.value
            result["error"] = str(e)
            result["success"] = False

        result["end_time"] = datetime.utcnow().isoformat()

        # Registrar en log de acciones
        self.action_log.append(result)

        return result

    def _validate_checkpoint(
        self,
        checkpoint: Dict[str, Any],
        previous_action_result: Dict[str, Any],
        dry_run: bool
    ) -> Dict[str, Any]:
        """Valida un checkpoint"""
        checkpoint_id = checkpoint.get("checkpoint_id")

        logger.info(f"Validando checkpoint: {checkpoint_id}")

        # En modo dry_run o si la acción previa fue exitosa, pasar checkpoint
        passed = dry_run or previous_action_result.get("success", False)

        result = {
            "checkpoint_id": checkpoint_id,
            "passed": passed,
            "timestamp": datetime.utcnow().isoformat(),
            "validation": checkpoint.get("validation"),
            "reason": "OK" if passed else "Acción previa falló"
        }

        return result

    def execute(
        self,
        decision: Dict[str, Any],
        context: Optional[Dict[str, Any]] = None,
        dry_run: bool = False
    ) -> Dict[str, Any]:
        """
        Ejecuta la fase ACT completa

        Args:
            decision: Resultados de la fase DECIDE
            context: Contexto de ejecución
            dry_run: Si True, simula la ejecución

        Returns:
            Resultado completo de la fase ACT
        """
        logger.info("=== INICIANDO FASE ACT ===")

        if not decision or not decision.get("ready_for_act"):
            logger.error("Decisión no válida o no lista para ACT")
            return {
                "phase": "ACT",
                "error": "Invalid decision",
                "completed": False
            }

        # 1. Generar plan de ejecución
        execution_plan = self.generate_execution_plan(decision, context)

        if "error" in execution_plan:
            return {
                "phase": "ACT",
                "error": execution_plan["error"],
                "completed": False
            }

        # 2. Ejecutar plan
        execution_results = self.execute_plan(execution_plan, dry_run)

        # 3. Generar feedback
        feedback = self._generate_feedback(execution_plan, execution_results)

        # 4. Compilar resultado
        result = {
            "phase": "ACT",
            "timestamp": datetime.utcnow().isoformat(),
            "execution_plan": execution_plan,
            "execution_results": execution_results,
            "feedback": feedback,
            "summary": {
                "total_actions": len(execution_plan.get("actions", [])),
                "actions_completed": len([a for a in execution_results.get("actions_executed", []) if a.get("success")]),
                "actions_failed": len([a for a in execution_results.get("actions_executed", []) if not a.get("success")]),
                "checkpoints_passed": len([cp for cp in execution_results.get("checkpoints_passed", []) if cp.get("passed")]),
                "overall_status": execution_results.get("status"),
                "dry_run": dry_run
            },
            "completed": execution_results.get("status") in ["completed", "aborted"]
        }

        logger.info("=== FASE ACT COMPLETADA ===")
        logger.info(f"Estado: {result['summary']['overall_status']}")

        self.executions.append(result)

        return result

    def _generate_feedback(
        self,
        execution_plan: Dict[str, Any],
        execution_results: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Genera feedback del ciclo OODA"""
        return {
            "timestamp": datetime.utcnow().isoformat(),
            "overall_success": execution_results.get("status") == "completed",
            "metrics_collected": {
                "planned_actions": len(execution_plan.get("actions", [])),
                "executed_actions": len(execution_results.get("actions_executed", [])),
                "success_rate": self._calculate_success_rate(execution_results),
                "execution_duration": self._calculate_duration(execution_results)
            },
            "lessons_learned": self._extract_lessons_learned(execution_results),
            "recommendations_for_next_cycle": self._generate_next_cycle_recommendations(execution_results),
            "ready_for_observe": True  # Reiniciar ciclo OODA
        }

    def _calculate_success_rate(self, execution_results: Dict[str, Any]) -> float:
        """Calcula tasa de éxito de acciones"""
        actions = execution_results.get("actions_executed", [])
        if not actions:
            return 0.0

        successful = len([a for a in actions if a.get("success")])
        return (successful / len(actions)) * 100

    def _calculate_duration(self, execution_results: Dict[str, Any]) -> str:
        """Calcula duración de la ejecución"""
        start = execution_results.get("start_time")
        end = execution_results.get("end_time")

        if not start or not end:
            return "N/A"

        try:
            start_dt = datetime.fromisoformat(start)
            end_dt = datetime.fromisoformat(end)
            duration = (end_dt - start_dt).total_seconds()

            if duration < 60:
                return f"{int(duration)} segundos"
            elif duration < 3600:
                return f"{int(duration/60)} minutos"
            else:
                return f"{duration/3600:.1f} horas"
        except:
            return "N/A"

    def _extract_lessons_learned(self, execution_results: Dict[str, Any]) -> List[str]:
        """Extrae lecciones aprendidas"""
        lessons = []

        failed_actions = [a for a in execution_results.get("actions_executed", []) if not a.get("success")]

        if failed_actions:
            lessons.append(f"{len(failed_actions)} acción(es) fallaron - revisar handlers y prerrequisitos")

        if execution_results.get("status") == "aborted":
            lessons.append("Ejecución abortada - mejorar validaciones de checkpoints")

        if not lessons:
            lessons.append("Ejecución exitosa - mantener procedimientos actuales")

        return lessons

    def _generate_next_cycle_recommendations(self, execution_results: Dict[str, Any]) -> List[str]:
        """Genera recomendaciones para el próximo ciclo"""
        recommendations = []

        success_rate = self._calculate_success_rate(execution_results)

        if success_rate < 100:
            recommendations.append("Mejorar monitoreo de precondiciones antes de ejecutar acciones")

        if execution_results.get("status") == "aborted":
            recommendations.append("Revisar y ajustar condiciones de abort en checkpoints")

        recommendations.append("Continuar ciclo OODA para validar efectividad de acciones")

        return recommendations

    def get_latest_execution(self) -> Optional[Dict[str, Any]]:
        """Retorna la última ejecución realizada"""
        if self.executions:
            return self.executions[-1]
        return None

    def get_action_log(self, limit: int = 50) -> List[Dict[str, Any]]:
        """
        Retorna log de acciones ejecutadas

        Args:
            limit: Número máximo de acciones a retornar

        Returns:
            Lista de acciones del log
        """
        return self.action_log[-limit:]
