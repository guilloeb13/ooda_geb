"""
Procesadores de indicadores y métricas
"""
from typing import Dict, Any, List
import logging

logger = logging.getLogger(__name__)


def calculate_health_score(metrics: Dict[str, float]) -> float:
    """Calcula un score de salud general basado en métricas"""
    if not metrics:
        return 50.0

    total = sum(metrics.values())
    count = len(metrics)
    return min(100.0, max(0.0, (total / count)))


def calculate_risk_score(risks: List[Dict[str, Any]]) -> float:
    """Calcula score de riesgo basado en lista de riesgos"""
    if not risks:
        return 0.0

    severity_weights = {"low": 1, "medium": 3, "high": 5, "critical": 10}

    total_score = 0
    for risk in risks:
        severity = risk.get("severity", "medium")
        weight = severity_weights.get(severity, 3)
        probability = risk.get("probability", 0.5)
        if isinstance(probability, str):
            prob_map = {"low": 0.3, "medium": 0.5, "high": 0.8}
            probability = prob_map.get(probability, 0.5)

        total_score += weight * probability

    return min(100.0, total_score * 5)


def calculate_opportunity_score(opportunities: List[Dict[str, Any]]) -> float:
    """Calcula score de oportunidades"""
    if not opportunities:
        return 0.0

    benefit_weights = {"low": 1, "medium": 3, "high": 5}
    effort_weights = {"low": 3, "medium": 2, "high": 1}

    total_score = 0
    for opp in opportunities:
        benefit = opp.get("potential_benefit", "medium")
        effort = opp.get("effort_required", "medium")

        benefit_val = benefit_weights.get(benefit, 3)
        effort_val = effort_weights.get(effort, 2)

        total_score += benefit_val * effort_val

    return min(100.0, total_score * 3)
