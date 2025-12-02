"""
Agente DECIDE - Tercera fase del ciclo OODA
Responsable de generar Cursos de Acción (COAs) y priorizarlos
"""
import logging
from typing import Dict, Any, List, Optional
from datetime import datetime
import json

logger = logging.getLogger(__name__)


class DecideAgent:
    """
    Agente responsable de la fase DECIDE del ciclo OODA.
    Genera y prioriza Cursos de Acción (COAs).
    """

    def __init__(self, ollama_client=None):
        """
        Inicializa el agente Decide

        Args:
            ollama_client: Cliente de Ollama para análisis IA
        """
        self.ollama_client = ollama_client
        self.decisions = []
        logger.info("DecideAgent inicializado")

    def generate_coas(
        self,
        orientation: Dict[str, Any],
        context: Optional[Dict[str, Any]] = None,
        num_coas: int = 3
    ) -> List[Dict[str, Any]]:
        """
        Genera Cursos de Acción (COAs) basados en la orientación

        Args:
            orientation: Resultados de la fase ORIENT
            context: Contexto adicional
            num_coas: Número de COAs a generar

        Returns:
            Lista de COAs generados
        """
        logger.info(f"Generando {num_coas} Cursos de Acción (COAs)")

        coas = []

        risks = orientation.get("risks", [])
        opportunities = orientation.get("opportunities", [])
        overall_status = orientation.get("situational_awareness", {}).get("overall_status", "normal")

        # COA 1: Respuesta a riesgos críticos (si existen)
        high_risks = [r for r in risks if r.get("severity") == "high"]
        if high_risks:
            coa = self._generate_risk_mitigation_coa(high_risks, context)
            coas.append(coa)

        # COA 2: Aprovechar oportunidades (si existen)
        if opportunities:
            coa = self._generate_opportunity_coa(opportunities, context)
            coas.append(coa)

        # COA 3: Mantener status quo y monitorear
        if overall_status in ["normal", "favorable"]:
            coa = self._generate_status_quo_coa(orientation, context)
            coas.append(coa)

        # COA 4: Enfoque balanceado (riesgos + oportunidades)
        if len(risks) > 0 and len(opportunities) > 0:
            coa = self._generate_balanced_coa(risks, opportunities, context)
            coas.append(coa)

        # COA 5: Acción preventiva
        if len(risks) > 0:
            coa = self._generate_preventive_coa(risks, context)
            coas.append(coa)

        # Limitar al número solicitado
        coas = coas[:num_coas] if len(coas) > num_coas else coas

        # Si necesitamos más COAs, usamos IA
        if len(coas) < num_coas and self.ollama_client:
            ai_coas = self._generate_coas_with_ai(orientation, context, num_coas - len(coas))
            coas.extend(ai_coas)

        # Asignar IDs únicos
        for i, coa in enumerate(coas):
            coa["coa_id"] = f"COA-{i+1:02d}"

        logger.info(f"Generados {len(coas)} COAs")

        return coas

    def _generate_risk_mitigation_coa(
        self,
        high_risks: List[Dict[str, Any]],
        context: Optional[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Genera COA enfocado en mitigación de riesgos"""
        return {
            "name": "Mitigación de Riesgos Críticos",
            "description": f"Abordar inmediatamente {len(high_risks)} riesgo(s) crítico(s) identificado(s)",
            "type": "reactive",
            "pros": [
                "Reduce exposición a riesgos inmediatos",
                "Protege operaciones críticas",
                "Previene escalamiento de problemas"
            ],
            "cons": [
                "Enfoque reactivo",
                "Puede consumir recursos significativos",
                "Posterga aprovechamiento de oportunidades"
            ],
            "priority": "Alta",
            "risk_level": "Medio",
            "success_probability": "75%",
            "expected_impact": "Alto",
            "resources_required": [
                "Personal técnico especializado",
                "Tiempo de respuesta inmediato",
                "Herramientas de diagnóstico"
            ],
            "execution_time": "Inmediato (0-2 horas)",
            "dependencies": [
                "Disponibilidad de personal",
                "Acceso a sistemas críticos"
            ],
            "target_risks": [r.get("risk_id") for r in high_risks],
            "kpis": [
                "Reducción de alertas críticas",
                "Tiempo de resolución",
                "Tasa de recurrencia"
            ]
        }

    def _generate_opportunity_coa(
        self,
        opportunities: List[Dict[str, Any]],
        context: Optional[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Genera COA enfocado en aprovechar oportunidades"""
        top_opps = sorted(
            opportunities,
            key=lambda o: o.get("priority_score", 0),
            reverse=True
        )[:3]

        return {
            "name": "Capitalizar Oportunidades Detectadas",
            "description": f"Aprovechar las {len(top_opps)} principales oportunidades identificadas",
            "type": "proactive",
            "pros": [
                "Mejora continua de operaciones",
                "Optimización de recursos",
                "Ventaja competitiva",
                "ROI positivo esperado"
            ],
            "cons": [
                "Requiere inversión inicial",
                "Resultados a mediano plazo",
                "Puede distraer de operaciones actuales"
            ],
            "priority": "Media",
            "risk_level": "Bajo",
            "success_probability": "65%",
            "expected_impact": "Medio-Alto",
            "resources_required": [
                "Equipo de optimización",
                "Presupuesto de mejora continua",
                "Herramientas de análisis"
            ],
            "execution_time": "Planificado (1-4 semanas)",
            "dependencies": [
                "Aprobación de inversión",
                "Capacidad disponible del equipo"
            ],
            "target_opportunities": [o.get("opportunity_id") for o in top_opps],
            "kpis": [
                "ROI de las mejoras",
                "Eficiencia operacional",
                "Satisfacción de stakeholders"
            ]
        }

    def _generate_status_quo_coa(
        self,
        orientation: Dict[str, Any],
        context: Optional[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Genera COA de mantener status quo con monitoreo"""
        return {
            "name": "Mantener Operación Normal con Monitoreo Activo",
            "description": "Continuar operaciones actuales con vigilancia reforzada",
            "type": "monitoring",
            "pros": [
                "Mínima interrupción operacional",
                "Bajo consumo de recursos",
                "Permite observación de evolución natural",
                "Mantiene estabilidad"
            ],
            "cons": [
                "No aborda problemas latentes",
                "Puede perder oportunidades de mejora",
                "Riesgo de complacencia"
            ],
            "priority": "Baja",
            "risk_level": "Bajo",
            "success_probability": "85%",
            "expected_impact": "Bajo",
            "resources_required": [
                "Sistema de monitoreo automático",
                "Personal de guardia",
                "Protocolos de escalamiento"
            ],
            "execution_time": "Continuo",
            "dependencies": [
                "Sistemas de monitoreo operativos",
                "Canales de comunicación activos"
            ],
            "kpis": [
                "Tiempo de detección de cambios",
                "Disponibilidad de sistemas",
                "Cumplimiento de SLAs"
            ]
        }

    def _generate_balanced_coa(
        self,
        risks: List[Dict[str, Any]],
        opportunities: List[Dict[str, Any]],
        context: Optional[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Genera COA balanceado entre riesgos y oportunidades"""
        return {
            "name": "Enfoque Balanceado: Mitigación + Optimización",
            "description": "Abordar riesgos principales mientras se aprovechan oportunidades de bajo esfuerzo",
            "type": "balanced",
            "pros": [
                "Balance entre reactivo y proactivo",
                "Maximiza valor obtenido",
                "Gestión eficiente de recursos",
                "Enfoque holístico"
            ],
            "cons": [
                "Complejidad de coordinación",
                "Requiere priorización cuidadosa",
                "Riesgo de dispersión de esfuerzos"
            ],
            "priority": "Alta",
            "risk_level": "Medio",
            "success_probability": "70%",
            "expected_impact": "Alto",
            "resources_required": [
                "Equipo multidisciplinario",
                "Herramientas de gestión de proyectos",
                "Budget flexible"
            ],
            "execution_time": "Faseado (1-2 semanas)",
            "dependencies": [
                "Coordinación entre equipos",
                "Aprobación de recursos"
            ],
            "phases": [
                "Fase 1: Mitigar riesgos críticos (días 1-3)",
                "Fase 2: Implementar mejoras rápidas (días 4-7)",
                "Fase 3: Optimizaciones planificadas (semanas 2+)"
            ],
            "kpis": [
                "Reducción de riesgos (%)",
                "Beneficios de optimización",
                "Utilización de recursos"
            ]
        }

    def _generate_preventive_coa(
        self,
        risks: List[Dict[str, Any]],
        context: Optional[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Genera COA preventivo"""
        return {
            "name": "Acciones Preventivas y Fortalecimiento",
            "description": "Implementar medidas preventivas para evitar materialización de riesgos",
            "type": "preventive",
            "pros": [
                "Previene problemas futuros",
                "Fortalece resiliencia operacional",
                "Reduce incidentes a largo plazo",
                "Mejora cultura de seguridad"
            ],
            "cons": [
                "Beneficios a largo plazo",
                "Inversión inicial significativa",
                "Requiere cambio cultural"
            ],
            "priority": "Media",
            "risk_level": "Bajo",
            "success_probability": "80%",
            "expected_impact": "Medio",
            "resources_required": [
                "Programa de capacitación",
                "Actualización de procedimientos",
                "Inversión en redundancia"
            ],
            "execution_time": "Planificado (2-4 semanas)",
            "dependencies": [
                "Compromiso de liderazgo",
                "Budget de mejora continua"
            ],
            "kpis": [
                "Reducción de incidentes",
                "Mean Time Between Failures (MTBF)",
                "Nivel de preparación"
            ]
        }

    def _generate_coas_with_ai(
        self,
        orientation: Dict[str, Any],
        context: Optional[Dict[str, Any]],
        num_coas: int
    ) -> List[Dict[str, Any]]:
        """Genera COAs adicionales usando IA"""
        if not self.ollama_client:
            return []

        logger.info(f"Generando {num_coas} COAs adicionales con IA")

        try:
            # Preparar situación
            situation = self._prepare_situation_description(orientation)

            # Preparar restricciones
            constraints = context.get("constraints", []) if context else []
            if not constraints:
                constraints = [
                    "Presupuesto limitado",
                    "Personal disponible estándar",
                    "Tiempo de respuesta < 24 horas para acciones críticas"
                ]

            # Preparar objetivos
            objectives = context.get("objectives", []) if context else []
            if not objectives:
                objectives = [
                    "Mantener seguridad operacional",
                    "Optimizar eficiencia",
                    "Minimizar costos",
                    "Cumplir SLAs"
                ]

            # Generar COAs con IA
            ai_coas = self.ollama_client.generate_coas(
                situation=situation,
                constraints=constraints,
                objectives=objectives,
                model=context.get("model", "llama3") if context else "llama3",
                num_coas=num_coas
            )

            return ai_coas

        except Exception as e:
            logger.error(f"Error generando COAs con IA: {e}")
            return []

    def _prepare_situation_description(self, orientation: Dict[str, Any]) -> str:
        """Prepara descripción de la situación para IA"""
        risks = orientation.get("risks", [])
        opportunities = orientation.get("opportunities", [])
        status = orientation.get("situational_awareness", {})

        description = f"""
SITUACIÓN OPERACIONAL:
- Estado general: {status.get('overall_status', 'normal')}
- Nivel de riesgo: {status.get('risk_level', 'low')}
- Nivel de oportunidades: {status.get('opportunity_level', 'low')}
- Confianza del análisis: {status.get('confidence', 0.8) * 100:.1f}%

RIESGOS IDENTIFICADOS: {len(risks)}
{self._format_risks_summary(risks[:3])}

OPORTUNIDADES IDENTIFICADAS: {len(opportunities)}
{self._format_opportunities_summary(opportunities[:3])}
"""
        return description.strip()

    def _format_risks_summary(self, risks: List[Dict[str, Any]]) -> str:
        """Formatea resumen de riesgos"""
        if not risks:
            return "- Ningún riesgo significativo"

        summary = []
        for risk in risks:
            summary.append(
                f"- [{risk.get('severity', 'unknown')}] {risk.get('description', 'Sin descripción')}"
            )
        return "\n".join(summary)

    def _format_opportunities_summary(self, opportunities: List[Dict[str, Any]]) -> str:
        """Formatea resumen de oportunidades"""
        if not opportunities:
            return "- Ninguna oportunidad significativa"

        summary = []
        for opp in opportunities:
            summary.append(
                f"- [{opp.get('potential_benefit', 'unknown')}] {opp.get('description', 'Sin descripción')}"
            )
        return "\n".join(summary)

    def evaluate_coas(self, coas: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Evalúa y prioriza COAs

        Args:
            coas: Lista de COAs a evaluar

        Returns:
            COAs evaluados y ordenados por prioridad
        """
        logger.info(f"Evaluando {len(coas)} COAs")

        for coa in coas:
            # Calcular score de prioridad
            priority_score = self._calculate_coa_priority_score(coa)
            coa["priority_score"] = priority_score

            # Calcular relación beneficio/esfuerzo
            impact_score = self._impact_to_score(coa.get("expected_impact", "Medio"))
            effort_score = self._parse_execution_time_to_score(coa.get("execution_time", ""))
            coa["benefit_effort_ratio"] = impact_score / max(effort_score, 1)

            # Calcular score general
            success_prob = self._parse_probability(coa.get("success_probability", "50%"))
            risk_factor = self._risk_level_to_factor(coa.get("risk_level", "Medio"))

            overall_score = (priority_score * 0.4 +
                           impact_score * 0.3 +
                           success_prob * 0.2 -
                           risk_factor * 0.1)

            coa["overall_score"] = round(overall_score, 2)

        # Ordenar por score general
        coas.sort(key=lambda c: c.get("overall_score", 0), reverse=True)

        logger.info("Evaluación de COAs completada")

        return coas

    def _calculate_coa_priority_score(self, coa: Dict[str, Any]) -> int:
        """Calcula score de prioridad del COA"""
        priority_map = {"Alta": 3, "Media": 2, "Baja": 1}
        return priority_map.get(coa.get("priority", "Media"), 2) * 3

    def _impact_to_score(self, impact: str) -> int:
        """Convierte nivel de impacto a score"""
        impact_lower = impact.lower()
        if "alto" in impact_lower:
            return 9
        elif "medio" in impact_lower:
            return 5
        else:
            return 2

    def _parse_execution_time_to_score(self, execution_time: str) -> int:
        """Convierte tiempo de ejecución a score (menor tiempo = mayor score)"""
        time_lower = execution_time.lower()
        if "inmediato" in time_lower or "hora" in time_lower:
            return 1
        elif "día" in time_lower or "semana" in time_lower:
            return 3
        elif "mes" in time_lower:
            return 6
        else:
            return 4

    def _parse_probability(self, probability: str) -> float:
        """Parsea probabilidad de éxito a valor numérico"""
        try:
            return float(probability.replace("%", "")) / 10
        except:
            return 5.0

    def _risk_level_to_factor(self, risk_level: str) -> int:
        """Convierte nivel de riesgo a factor (mayor riesgo = mayor factor)"""
        risk_map = {"Alto": 6, "Medio": 3, "Bajo": 1}
        return risk_map.get(risk_level, 3)

    def select_recommended_coa(
        self,
        evaluated_coas: List[Dict[str, Any]],
        context: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Selecciona el COA recomendado

        Args:
            evaluated_coas: Lista de COAs evaluados
            context: Contexto adicional

        Returns:
            COA recomendado con justificación
        """
        if not evaluated_coas:
            return {
                "recommended_coa": None,
                "justification": "No hay COAs disponibles",
                "contingency_coa": None
            }

        # El primer COA (mayor score) es el recomendado
        recommended = evaluated_coas[0]

        # El segundo COA es el de contingencia
        contingency = evaluated_coas[1] if len(evaluated_coas) > 1 else None

        justification = self._generate_justification(recommended, evaluated_coas)

        return {
            "recommended_coa": recommended,
            "justification": justification,
            "contingency_coa": contingency,
            "selection_criteria": {
                "overall_score": recommended.get("overall_score"),
                "priority": recommended.get("priority"),
                "success_probability": recommended.get("success_probability"),
                "expected_impact": recommended.get("expected_impact"),
                "risk_level": recommended.get("risk_level")
            }
        }

    def _generate_justification(
        self,
        recommended_coa: Dict[str, Any],
        all_coas: List[Dict[str, Any]]
    ) -> str:
        """Genera justificación para el COA recomendado"""
        coa_name = recommended_coa.get("name", "COA Seleccionado")
        score = recommended_coa.get("overall_score", 0)
        priority = recommended_coa.get("priority", "Media")
        impact = recommended_coa.get("expected_impact", "Medio")
        success_prob = recommended_coa.get("success_probability", "N/A")

        justification = f"""
El COA '{coa_name}' ha sido seleccionado como el curso de acción recomendado basándose en:

1. Score General: {score:.2f} (el más alto de {len(all_coas)} opciones evaluadas)
2. Prioridad: {priority}
3. Impacto Esperado: {impact}
4. Probabilidad de Éxito: {success_prob}
5. Nivel de Riesgo: {recommended_coa.get('risk_level', 'N/A')}

Principales ventajas:
{chr(10).join(f"  • {pro}" for pro in recommended_coa.get('pros', [])[:3])}

Este COA proporciona el mejor balance entre impacto, probabilidad de éxito y nivel de riesgo.
"""
        return justification.strip()

    def execute(
        self,
        orientation: Dict[str, Any],
        context: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Ejecuta la fase DECIDE completa

        Args:
            orientation: Resultados de la fase ORIENT
            context: Contexto de ejecución

        Returns:
            Resultado completo de la fase DECIDE
        """
        logger.info("=== INICIANDO FASE DECIDE ===")

        if not orientation or not orientation.get("ready_for_decide"):
            logger.error("Orientación no válida o no lista para DECIDE")
            return {
                "phase": "DECIDE",
                "error": "Invalid orientation",
                "ready_for_act": False
            }

        # 1. Generar COAs
        num_coas = context.get("num_coas", 3) if context else 3
        coas = self.generate_coas(orientation, context, num_coas)

        # 2. Evaluar COAs
        evaluated_coas = self.evaluate_coas(coas)

        # 3. Seleccionar COA recomendado
        recommendation = self.select_recommended_coa(evaluated_coas, context)

        # 4. Compilar resultado
        result = {
            "phase": "DECIDE",
            "timestamp": datetime.utcnow().isoformat(),
            "coas_generated": evaluated_coas,
            "recommendation": recommendation,
            "decision_matrix": {
                "total_coas": len(evaluated_coas),
                "evaluation_criteria": [
                    "Priority Score",
                    "Impact",
                    "Success Probability",
                    "Risk Level",
                    "Benefit/Effort Ratio"
                ],
                "top_coa": recommendation.get("recommended_coa", {}).get("name", "N/A")
            },
            "summary": {
                "total_coas_evaluated": len(evaluated_coas),
                "recommended_coa_id": recommendation.get("recommended_coa", {}).get("coa_id", "N/A"),
                "contingency_coa_id": recommendation.get("contingency_coa", {}).get("coa_id", "N/A"),
                "decision_confidence": "high" if len(evaluated_coas) >= 3 else "medium"
            },
            "ready_for_act": True
        }

        logger.info("=== FASE DECIDE COMPLETADA ===")
        logger.info(f"COA Recomendado: {result['summary']['recommended_coa_id']}")

        self.decisions.append(result)

        return result

    def get_latest_decision(self) -> Optional[Dict[str, Any]]:
        """Retorna la última decisión realizada"""
        if self.decisions:
            return self.decisions[-1]
        return None
