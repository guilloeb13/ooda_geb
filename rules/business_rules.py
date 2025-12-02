"""
Reglas de negocio empresariales
"""
from typing import Dict, Any, List
import logging

logger = logging.getLogger(__name__)


class BusinessRulesEngine:
    """Motor de reglas de negocio empresariales"""

    def __init__(self):
        self.rules = []
        logger.info("BusinessRulesEngine inicializado")

    def evaluate_risks(self, observations: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Evalúa riesgos basados en reglas de negocio"""
        risks = []

        # Regla: Revenue bajo target
        normalized_data = observations.get("normalized_data", {})
        operational_data = normalized_data.get("operational_data", {})

        if "kpi_data" in operational_data:
            kpi_data = operational_data["kpi_data"]
            if isinstance(kpi_data, dict) and "kpis" in kpi_data:
                revenue_status = kpi_data.get("kpis", {}).get("financial", {}).get("revenue", {}).get("status")
                if revenue_status == "below_target":
                    risks.append({
                        "risk_id": "BUS-RISK-001",
                        "type": "financial",
                        "severity": "high",
                        "source": "business_rules",
                        "description": "Revenue below target threshold",
                        "probability": "high",
                        "impact": "high",
                        "priority_score": 9,
                        "mitigation": "Review sales strategy and pricing"
                    })

        # Regla: Cash flow bajo
        if "resource_data" in operational_data:
            resource_data = operational_data["resource_data"]
            if isinstance(resource_data, dict) and "resources" in resource_data:
                days_cash = resource_data.get("resources", {}).get("financial", {}).get("days_cash_on_hand", 100)
                if days_cash < 45:
                    risks.append({
                        "risk_id": "BUS-RISK-002",
                        "type": "financial",
                        "severity": "high",
                        "source": "business_rules",
                        "description": f"Low cash reserves ({days_cash} days)",
                        "probability": "high",
                        "impact": "high",
                        "priority_score": 9,
                        "mitigation": "Improve collections, reduce expenses"
                    })

        return risks

    def evaluate_opportunities(self, observations: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Evalúa oportunidades basadas en reglas de negocio"""
        opportunities = []

        normalized_data = observations.get("normalized_data", {})
        operational_data = normalized_data.get("operational_data", {})

        # Oportunidad: Alta satisfacción del cliente
        if "kpi_data" in operational_data:
            kpi_data = operational_data["kpi_data"]
            if isinstance(kpi_data, dict) and "kpis" in kpi_data:
                satisfaction = kpi_data.get("kpis", {}).get("customer", {}).get("satisfaction_score", 0)
                if satisfaction >= 4.5:
                    opportunities.append({
                        "opportunity_id": "BUS-OPP-001",
                        "type": "growth",
                        "description": "High customer satisfaction enables upsell/cross-sell opportunities",
                        "potential_benefit": "high",
                        "effort_required": "medium",
                        "priority_score": 6,
                        "recommended_action": "Launch customer referral program"
                    })

        return opportunities
