"""
Reglas operacionales aeronáuticas
"""
from typing import Dict, Any, List
import logging

logger = logging.getLogger(__name__)


class AviationRulesEngine:
    """Motor de reglas aeronáuticas"""

    def __init__(self):
        logger.info("AviationRulesEngine inicializado")

    def evaluate_risks(self, observations: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Evalúa riesgos aeronáuticos"""
        risks = []

        normalized_data = observations.get("normalized_data", {})
        operational_data = normalized_data.get("operational_data", {})

        # Regla: Condiciones meteorológicas adversas
        if "weather_data" in operational_data:
            weather_data = operational_data["weather_data"]
            if isinstance(weather_data, dict) and "reports" in weather_data:
                for report in weather_data.get("reports", []):
                    if report.get("conditions") == "IFR":
                        risks.append({
                            "risk_id": f"AV-RISK-WX-{report.get('airport')}",
                            "type": "weather",
                            "severity": "medium",
                            "source": "aviation_rules",
                            "description": f"IFR conditions at {report.get('airport')}",
                            "probability": "high",
                            "impact": "medium",
                            "priority_score": 6,
                            "mitigation": "Monitor weather, prepare alternate airports"
                        })

        # Regla: Mantenimiento crítico pendiente
        if "maintenance_data" in operational_data:
            maint_data = operational_data["maintenance_data"]
            if isinstance(maint_data, dict):
                critical_count = maint_data.get("critical_count", 0)
                overdue_count = maint_data.get("overdue_count", 0)

                if critical_count > 0 or overdue_count > 0:
                    risks.append({
                        "risk_id": "AV-RISK-MX-001",
                        "type": "maintenance",
                        "severity": "high",
                        "source": "aviation_rules",
                        "description": f"Critical maintenance items: {critical_count}, Overdue: {overdue_count}",
                        "probability": "high",
                        "impact": "high",
                        "priority_score": 9,
                        "mitigation": "Ground affected aircraft, expedite maintenance"
                    })

        return risks

    def evaluate_opportunities(self, observations: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Evalúa oportunidades aeronáuticas"""
        opportunities = []

        normalized_data = observations.get("normalized_data", {})
        operational_data = normalized_data.get("operational_data", {})

        # Oportunidad: Alta performance operacional
        if "operations" in operational_data:
            ops_data = operational_data["operations"]
            if isinstance(ops_data, dict) and "metrics" in ops_data:
                otp = ops_data.get("metrics", {}).get("on_time_performance_pct", 0)
                if otp >= 95.0:
                    opportunities.append({
                        "opportunity_id": "AV-OPP-001",
                        "type": "operational_excellence",
                        "description": f"Excellent on-time performance ({otp:.1f}%)",
                        "potential_benefit": "high",
                        "effort_required": "low",
                        "priority_score": 6,
                        "recommended_action": "Market reliability, optimize schedule density"
                    })

        return opportunities
