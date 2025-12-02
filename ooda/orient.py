"""
Agente ORIENT - Segunda fase del ciclo OODA
Responsable de analizar contexto, identificar riesgos y oportunidades
"""
import logging
from typing import Dict, Any, List, Optional
from datetime import datetime
import json

logger = logging.getLogger(__name__)


class OrientAgent:
    """
    Agente responsable de la fase ORIENT del ciclo OODA.
    Analiza el contexto, identifica riesgos y oportunidades.
    """

    def __init__(self, ollama_client=None, rules_engine=None):
        """
        Inicializa el agente Orient

        Args:
            ollama_client: Cliente de Ollama para análisis IA
            rules_engine: Motor de reglas de negocio
        """
        self.ollama_client = ollama_client
        self.rules_engine = rules_engine
        self.orientations = []
        self.historical_data = []
        logger.info("OrientAgent inicializado")

    def add_historical_context(self, historical_data: Dict[str, Any]):
        """
        Añade datos históricos para comparación

        Args:
            historical_data: Datos históricos relevantes
        """
        self.historical_data.append({
            "data": historical_data,
            "timestamp": datetime.utcnow().isoformat()
        })
        logger.info("Datos históricos añadidos")

    def analyze_trends(self, observations: Dict[str, Any]) -> Dict[str, Any]:
        """
        Analiza tendencias en los datos observados

        Args:
            observations: Datos de la fase OBSERVE

        Returns:
            Análisis de tendencias
        """
        logger.info("Analizando tendencias")

        trends = {
            "timestamp": datetime.utcnow().isoformat(),
            "identified_trends": [],
            "patterns": [],
            "correlations": []
        }

        normalized_data = observations.get("normalized_data", {})

        # Análisis de alertas
        alerts = normalized_data.get("alerts", [])
        if alerts:
            alert_trend = {
                "type": "alerts",
                "count": len(alerts),
                "severity_distribution": self._analyze_severity_distribution(alerts),
                "trend": "increasing" if len(alerts) > 5 else "normal"
            }
            trends["identified_trends"].append(alert_trend)

        # Análisis de anomalías
        anomalies = normalized_data.get("anomalies", [])
        if anomalies:
            anomaly_trend = {
                "type": "anomalies",
                "count": len(anomalies),
                "fields_affected": list(set(a.get("field", "unknown") for a in anomalies)),
                "trend": "increasing" if len(anomalies) > 3 else "normal"
            }
            trends["identified_trends"].append(anomaly_trend)

        # Análisis de calidad de datos
        quality = normalized_data.get("quality_metrics", {})
        data_quality_trend = {
            "type": "data_quality",
            "completeness": quality.get("data_completeness", 0),
            "trend": "good" if quality.get("data_completeness", 0) > 80 else "degraded"
        }
        trends["identified_trends"].append(data_quality_trend)

        # Patrones detectados
        if len(alerts) > 3 and len(anomalies) > 2:
            trends["patterns"].append({
                "pattern": "correlated_issues",
                "description": "Alta correlación entre alertas y anomalías",
                "confidence": "medium"
            })

        logger.info(f"Tendencias identificadas: {len(trends['identified_trends'])}")

        return trends

    def _analyze_severity_distribution(self, alerts: List[Dict[str, Any]]) -> Dict[str, int]:
        """Analiza la distribución de severidad de alertas"""
        distribution = {"high": 0, "medium": 0, "low": 0}
        for alert in alerts:
            severity = alert.get("severity", "low")
            if severity in distribution:
                distribution[severity] += 1
        return distribution

    def identify_risks(
        self,
        observations: Dict[str, Any],
        trends: Dict[str, Any]
    ) -> List[Dict[str, Any]]:
        """
        Identifica riesgos operacionales

        Args:
            observations: Datos observados
            trends: Análisis de tendencias

        Returns:
            Lista de riesgos identificados
        """
        logger.info("Identificando riesgos")

        risks = []
        normalized_data = observations.get("normalized_data", {})

        # Riesgos basados en alertas críticas
        alerts = normalized_data.get("alerts", [])
        critical_alerts = [a for a in alerts if a.get("severity") == "high"]

        for alert in critical_alerts:
            risk = {
                "risk_id": f"RISK-ALERT-{len(risks)+1}",
                "type": "operational",
                "severity": "high",
                "source": alert.get("source", "unknown"),
                "description": f"Alerta crítica: {alert.get('alert', 'Sin descripción')}",
                "probability": "high",
                "impact": "high",
                "priority_score": self._calculate_priority_score("high", "high"),
                "mitigation": "Requiere atención inmediata",
                "timestamp": datetime.utcnow().isoformat()
            }
            risks.append(risk)

        # Riesgos basados en anomalías
        anomalies = normalized_data.get("anomalies", [])
        if len(anomalies) >= 3:
            risk = {
                "risk_id": f"RISK-ANOM-{len(risks)+1}",
                "type": "data_quality",
                "severity": "medium",
                "source": "anomaly_detection",
                "description": f"Múltiples anomalías detectadas ({len(anomalies)})",
                "probability": "medium",
                "impact": "medium",
                "priority_score": self._calculate_priority_score("medium", "medium"),
                "mitigation": "Investigar fuentes de datos y validar sensores",
                "timestamp": datetime.utcnow().isoformat()
            }
            risks.append(risk)

        # Riesgos basados en calidad de datos
        quality = normalized_data.get("quality_metrics", {})
        if quality.get("data_completeness", 100) < 70:
            risk = {
                "risk_id": f"RISK-QUAL-{len(risks)+1}",
                "type": "data_quality",
                "severity": "medium",
                "source": "data_quality_monitor",
                "description": f"Calidad de datos degradada ({quality.get('data_completeness', 0):.1f}%)",
                "probability": "high",
                "impact": "medium",
                "priority_score": self._calculate_priority_score("high", "medium"),
                "mitigation": "Verificar conectividad y disponibilidad de fuentes de datos",
                "timestamp": datetime.utcnow().isoformat()
            }
            risks.append(risk)

        # Aplicar reglas de negocio si están disponibles
        if self.rules_engine:
            business_risks = self.rules_engine.evaluate_risks(observations)
            risks.extend(business_risks)

        # Ordenar por prioridad
        risks.sort(key=lambda r: r.get("priority_score", 0), reverse=True)

        logger.info(f"Riesgos identificados: {len(risks)}")

        return risks

    def identify_opportunities(
        self,
        observations: Dict[str, Any],
        trends: Dict[str, Any]
    ) -> List[Dict[str, Any]]:
        """
        Identifica oportunidades de mejora

        Args:
            observations: Datos observados
            trends: Análisis de tendencias

        Returns:
            Lista de oportunidades identificadas
        """
        logger.info("Identificando oportunidades")

        opportunities = []
        normalized_data = observations.get("normalized_data", {})

        # Oportunidad: Calidad de datos alta
        quality = normalized_data.get("quality_metrics", {})
        if quality.get("data_completeness", 0) >= 95:
            opportunities.append({
                "opportunity_id": f"OPP-{len(opportunities)+1}",
                "type": "optimization",
                "description": "Alta calidad de datos permite análisis predictivo avanzado",
                "potential_benefit": "high",
                "effort_required": "low",
                "priority_score": self._calculate_priority_score("high", "low"),
                "recommended_action": "Implementar modelos de ML para predicción proactiva",
                "timestamp": datetime.utcnow().isoformat()
            })

        # Oportunidad: Pocas alertas = operación estable
        alerts = normalized_data.get("alerts", [])
        if len(alerts) <= 2:
            opportunities.append({
                "opportunity_id": f"OPP-{len(opportunities)+1}",
                "type": "efficiency",
                "description": "Operación estable con mínimas alertas",
                "potential_benefit": "medium",
                "effort_required": "low",
                "priority_score": self._calculate_priority_score("medium", "low"),
                "recommended_action": "Optimizar recursos y reducir costos operacionales",
                "timestamp": datetime.utcnow().isoformat()
            })

        # Aplicar reglas de negocio si están disponibles
        if self.rules_engine:
            business_opportunities = self.rules_engine.evaluate_opportunities(observations)
            opportunities.extend(business_opportunities)

        # Ordenar por potencial beneficio
        opportunities.sort(key=lambda o: o.get("priority_score", 0), reverse=True)

        logger.info(f"Oportunidades identificadas: {len(opportunities)}")

        return opportunities

    def _calculate_priority_score(self, probability: str, impact: str) -> int:
        """
        Calcula score de prioridad basado en probabilidad e impacto

        Args:
            probability: high/medium/low
            impact: high/medium/low

        Returns:
            Score de 1-9
        """
        scores = {"high": 3, "medium": 2, "low": 1}
        prob_score = scores.get(probability, 1)
        impact_score = scores.get(impact, 1)
        return prob_score * impact_score

    def contextual_analysis_with_ai(
        self,
        observations: Dict[str, Any],
        trends: Dict[str, Any],
        risks: List[Dict[str, Any]],
        opportunities: List[Dict[str, Any]],
        context: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Realiza análisis contextual profundo usando IA

        Args:
            observations: Datos observados
            trends: Tendencias identificadas
            risks: Riesgos identificados
            opportunities: Oportunidades identificadas
            context: Contexto adicional

        Returns:
            Análisis contextual generado por IA
        """
        if not self.ollama_client:
            logger.warning("Cliente Ollama no disponible, saltando análisis IA")
            return {
                "ai_analysis": "No disponible - Cliente Ollama no configurado",
                "recommendations": []
            }

        logger.info("Iniciando análisis contextual IA")

        try:
            # Cargar prompt template
            prompt_template = self._load_prompt_template()

            # Preparar datos para el prompt
            analysis_data = {
                "observations_summary": observations.get("summary", {}),
                "trends": trends.get("identified_trends", []),
                "risks_count": len(risks),
                "high_risks": [r for r in risks if r.get("severity") == "high"],
                "opportunities_count": len(opportunities),
                "top_opportunities": opportunities[:3] if len(opportunities) > 0 else []
            }

            # KPIs
            kpis = {
                "data_quality": observations.get("normalized_data", {}).get("quality_metrics", {}),
                "alert_count": len(observations.get("normalized_data", {}).get("alerts", [])),
                "anomaly_count": len(observations.get("normalized_data", {}).get("anomalies", []))
            }

            # Construir prompt
            prompt = prompt_template.format(
                observations=json.dumps(analysis_data, indent=2),
                historical_context="No disponible" if not self.historical_data else f"{len(self.historical_data)} registros históricos",
                business_rules="Aplicadas" if self.rules_engine else "No configuradas",
                kpis=json.dumps(kpis, indent=2),
                sector=context.get("sector", "Aviación") if context else "Aviación",
                mission=context.get("mission", "Operaciones generales") if context else "Operaciones generales",
                resources=context.get("resources", "Estándar") if context else "Estándar",
                constraints=context.get("constraints", "Ninguna especificada") if context else "Ninguna especificada"
            )

            # Ejecutar análisis IA
            analysis = self.ollama_client.query(
                prompt=prompt,
                model=context.get("model", "llama3") if context else "llama3",
                temperature=0.5  # Balance entre creatividad y precisión
            )

            logger.info("Análisis contextual IA completado")

            return {
                "ai_analysis": analysis,
                "model_used": context.get("model", "llama3") if context else "llama3",
                "timestamp": datetime.utcnow().isoformat(),
                "input_summary": analysis_data
            }

        except Exception as e:
            logger.error(f"Error en análisis contextual IA: {e}")
            return {
                "ai_analysis": f"Error: {str(e)}",
                "error": True
            }

    def _load_prompt_template(self) -> str:
        """Carga el template de prompt para ORIENT"""
        try:
            with open("ai/prompts/orient_prompt.txt", "r", encoding="utf-8") as f:
                return f.read()
        except FileNotFoundError:
            logger.warning("Prompt template no encontrado, usando template por defecto")
            return """Analiza el contexto operacional:

OBSERVACIONES: {observations}
CONTEXTO HISTÓRICO: {historical_context}
KPIs: {kpis}

Proporciona:
1. Evaluación de la situación
2. Riesgos identificados
3. Oportunidades detectadas
4. Recomendaciones para DECIDE
"""

    def execute(
        self,
        observations: Dict[str, Any],
        context: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Ejecuta la fase ORIENT completa

        Args:
            observations: Resultados de la fase OBSERVE
            context: Contexto de ejecución

        Returns:
            Resultado completo de la fase ORIENT
        """
        logger.info("=== INICIANDO FASE ORIENT ===")

        if not observations or not observations.get("ready_for_orient"):
            logger.error("Observaciones no válidas o no listas para ORIENT")
            return {
                "phase": "ORIENT",
                "error": "Invalid observations",
                "ready_for_decide": False
            }

        # 1. Analizar tendencias
        trends = self.analyze_trends(observations)

        # 2. Identificar riesgos
        risks = self.identify_risks(observations, trends)

        # 3. Identificar oportunidades
        opportunities = self.identify_opportunities(observations, trends)

        # 4. Análisis contextual con IA
        ai_analysis = self.contextual_analysis_with_ai(
            observations, trends, risks, opportunities, context
        )

        # 5. Compilar resultado
        result = {
            "phase": "ORIENT",
            "timestamp": datetime.utcnow().isoformat(),
            "trends": trends,
            "risks": risks,
            "opportunities": opportunities,
            "ai_analysis": ai_analysis,
            "situational_awareness": {
                "overall_status": self._determine_overall_status(risks, opportunities),
                "risk_level": self._determine_risk_level(risks),
                "opportunity_level": self._determine_opportunity_level(opportunities),
                "confidence": self._calculate_confidence(observations)
            },
            "summary": {
                "total_trends": len(trends.get("identified_trends", [])),
                "total_risks": len(risks),
                "high_severity_risks": len([r for r in risks if r.get("severity") == "high"]),
                "total_opportunities": len(opportunities),
                "top_priority_items": self._get_top_priority_items(risks, opportunities)
            },
            "ready_for_decide": True
        }

        logger.info("=== FASE ORIENT COMPLETADA ===")
        logger.info(f"Resumen: {result['summary']}")

        self.orientations.append(result)

        return result

    def _determine_overall_status(
        self,
        risks: List[Dict[str, Any]],
        opportunities: List[Dict[str, Any]]
    ) -> str:
        """Determina el estado general de la situación"""
        high_risks = len([r for r in risks if r.get("severity") == "high"])

        if high_risks >= 3:
            return "critical"
        elif high_risks >= 1:
            return "caution"
        elif len(opportunities) >= 3:
            return "favorable"
        else:
            return "normal"

    def _determine_risk_level(self, risks: List[Dict[str, Any]]) -> str:
        """Determina el nivel de riesgo general"""
        if not risks:
            return "low"

        high_risks = len([r for r in risks if r.get("severity") == "high"])
        if high_risks >= 2:
            return "high"
        elif len(risks) >= 3:
            return "medium"
        else:
            return "low"

    def _determine_opportunity_level(self, opportunities: List[Dict[str, Any]]) -> str:
        """Determina el nivel de oportunidades"""
        if len(opportunities) >= 5:
            return "high"
        elif len(opportunities) >= 2:
            return "medium"
        else:
            return "low"

    def _calculate_confidence(self, observations: Dict[str, Any]) -> float:
        """Calcula el nivel de confianza del análisis"""
        quality = observations.get("normalized_data", {}).get("quality_metrics", {})
        data_completeness = quality.get("data_completeness", 0)

        # Confianza basada en calidad de datos
        return min(data_completeness / 100.0, 1.0)

    def _get_top_priority_items(
        self,
        risks: List[Dict[str, Any]],
        opportunities: List[Dict[str, Any]],
        limit: int = 5
    ) -> List[Dict[str, Any]]:
        """Obtiene los items de mayor prioridad (riesgos + oportunidades)"""
        all_items = []

        for risk in risks:
            all_items.append({
                "type": "risk",
                "priority_score": risk.get("priority_score", 0),
                "description": risk.get("description", ""),
                "severity": risk.get("severity", "unknown")
            })

        for opp in opportunities:
            all_items.append({
                "type": "opportunity",
                "priority_score": opp.get("priority_score", 0),
                "description": opp.get("description", ""),
                "benefit": opp.get("potential_benefit", "unknown")
            })

        all_items.sort(key=lambda x: x.get("priority_score", 0), reverse=True)

        return all_items[:limit]

    def get_latest_orientation(self) -> Optional[Dict[str, Any]]:
        """Retorna la última orientación realizada"""
        if self.orientations:
            return self.orientations[-1]
        return None
