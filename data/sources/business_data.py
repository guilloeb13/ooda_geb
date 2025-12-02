"""
Fuentes de datos empresariales
Simula recopilación de datos de KPIs, finanzas, recursos, competencia, etc.
"""
import random
from typing import Dict, Any, Optional
from datetime import datetime, timedelta
import logging

logger = logging.getLogger(__name__)


class KPIDataSource:
    """Fuente de KPIs (Key Performance Indicators) empresariales"""

    def get_data(self, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Obtiene KPIs empresariales"""
        logger.debug("Recopilando KPIs empresariales")

        # Simular KPIs con variación aleatoria
        revenue_target = 1000000
        revenue_actual = revenue_target * random.uniform(0.85, 1.15)

        customer_satisfaction = random.uniform(3.5, 5.0)
        employee_satisfaction = random.uniform(3.0, 4.8)

        kpis = {
            "financial": {
                "revenue": {
                    "target": revenue_target,
                    "actual": round(revenue_actual, 2),
                    "variance_pct": round(((revenue_actual - revenue_target) / revenue_target) * 100, 2),
                    "status": "on_track" if revenue_actual >= revenue_target * 0.95 else "below_target"
                },
                "costs": {
                    "target": 750000,
                    "actual": random.randint(700000, 850000),
                },
                "profit_margin_pct": random.uniform(8.0, 18.0),
                "burn_rate": random.randint(50000, 100000)
            },
            "operational": {
                "productivity": {
                    "units_per_hour": random.uniform(15.0, 25.0),
                    "target": 20.0,
                    "status": "good"
                },
                "quality_score": random.uniform(85.0, 98.0),
                "incident_count": random.randint(0, 10),
                "uptime_pct": random.uniform(95.0, 99.9)
            },
            "customer": {
                "satisfaction_score": round(customer_satisfaction, 2),
                "nps": random.randint(-10, 80),
                "retention_rate_pct": random.uniform(80.0, 95.0),
                "churn_rate_pct": random.uniform(2.0, 10.0),
                "active_customers": random.randint(500, 2000)
            },
            "employee": {
                "satisfaction_score": round(employee_satisfaction, 2),
                "turnover_rate_pct": random.uniform(5.0, 20.0),
                "absenteeism_rate_pct": random.uniform(2.0, 8.0),
                "headcount": random.randint(100, 500),
                "open_positions": random.randint(0, 25)
            }
        }

        # Generar alertas basadas en KPIs
        alerts = []
        if kpis["financial"]["revenue"]["status"] == "below_target":
            alerts.append("Revenue below target")
        if kpis["customer"]["satisfaction_score"] < 4.0:
            alerts.append("Customer satisfaction below acceptable level")
        if kpis["operational"]["incident_count"] > 5:
            alerts.append("High incident count")
        if kpis["employee"]["turnover_rate_pct"] > 15.0:
            alerts.append("Employee turnover above normal")

        return {
            "source": "kpi_data",
            "kpis": kpis,
            "alerts": alerts,
            "overall_health": self._calculate_health(kpis),
            "timestamp": datetime.utcnow().isoformat()
        }

    def _calculate_health(self, kpis: Dict[str, Any]) -> str:
        """Calcula salud general basada en KPIs"""
        issues = 0

        if kpis["financial"]["revenue"]["status"] == "below_target":
            issues += 2
        if kpis["customer"]["satisfaction_score"] < 4.0:
            issues += 2
        if kpis["operational"]["uptime_pct"] < 97.0:
            issues += 1
        if kpis["employee"]["turnover_rate_pct"] > 15.0:
            issues += 1

        if issues == 0:
            return "excellent"
        elif issues <= 2:
            return "good"
        elif issues <= 4:
            return "fair"
        else:
            return "poor"


class MarketDataSource:
    """Fuente de datos de mercado y competencia"""

    def get_data(self, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Obtiene datos de mercado"""
        logger.debug("Recopilando datos de mercado")

        market_data = {
            "market_size": random.randint(5000000, 10000000),
            "market_growth_rate_pct": random.uniform(-2.0, 8.0),
            "market_share_pct": random.uniform(5.0, 25.0),
            "competitor_count": random.randint(3, 15),
            "pricing_index": random.uniform(90.0, 110.0),  # 100 = market average
            "demand_index": random.uniform(85.0, 115.0),  # 100 = normal demand
            "competitive_pressure": random.choice(["low", "medium", "high"]),
            "emerging_trends": [
                random.choice([
                    "Digital transformation",
                    "Sustainability focus",
                    "Remote work adoption",
                    "AI integration",
                    "Customer experience enhancement"
                ])
                for _ in range(random.randint(1, 3))
            ]
        }

        # Alertas de mercado
        alerts = []
        if market_data["market_growth_rate_pct"] < 0:
            alerts.append("Market contraction detected")
        if market_data["competitive_pressure"] == "high":
            alerts.append("High competitive pressure")
        if market_data["demand_index"] < 90.0:
            alerts.append("Demand below normal levels")

        return {
            "source": "market_data",
            "data": market_data,
            "alerts": alerts,
            "timestamp": datetime.utcnow().isoformat()
        }


class ResourceDataSource:
    """Fuente de datos de recursos (humanos, materiales, financieros)"""

    def get_data(self, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Obtiene datos de recursos"""
        logger.debug("Recopilando datos de recursos")

        resources = {
            "human": {
                "total_employees": random.randint(100, 500),
                "available_now": random.randint(80, 450),
                "on_leave": random.randint(5, 30),
                "utilization_pct": random.uniform(70.0, 95.0),
                "overtime_hours": random.randint(0, 500)
            },
            "financial": {
                "cash_on_hand": random.randint(500000, 5000000),
                "credit_available": random.randint(100000, 2000000),
                "accounts_receivable": random.randint(200000, 1000000),
                "accounts_payable": random.randint(150000, 800000),
                "days_cash_on_hand": random.randint(30, 120)
            },
            "material": {
                "inventory_level_pct": random.uniform(60.0, 95.0),
                "stockout_items": random.randint(0, 15),
                "reorder_pending": random.randint(5, 50),
                "inventory_turnover": random.uniform(4.0, 12.0)
            },
            "technology": {
                "system_uptime_pct": random.uniform(95.0, 99.9),
                "license_utilization_pct": random.uniform(60.0, 90.0),
                "pending_upgrades": random.randint(0, 10),
                "security_incidents": random.randint(0, 5)
            }
        }

        # Alertas de recursos
        alerts = []
        if resources["financial"]["days_cash_on_hand"] < 45:
            alerts.append("Low cash reserves")
        if resources["human"]["utilization_pct"] > 90.0:
            alerts.append("High employee utilization - risk of burnout")
        if resources["material"]["stockout_items"] > 5:
            alerts.append("Multiple stockout items")
        if resources["technology"]["security_incidents"] > 2:
            alerts.append("Security incidents detected")

        return {
            "source": "resource_data",
            "resources": resources,
            "alerts": alerts,
            "resource_health": "good" if len(alerts) <= 1 else "concerning",
            "timestamp": datetime.utcnow().isoformat()
        }


class ProjectDataSource:
    """Fuente de datos de proyectos en curso"""

    def get_data(self, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Obtiene datos de proyectos"""
        logger.debug("Recopilando datos de proyectos")

        projects = []
        num_projects = random.randint(3, 10)

        statuses = ["on_track", "at_risk", "delayed", "completed"]
        priorities = ["low", "medium", "high", "critical"]

        for i in range(num_projects):
            progress = random.uniform(0.0, 100.0)
            budget_used = random.uniform(0.0, 120.0)

            status = random.choice(statuses)
            if progress > 90:
                status = "completed"
            elif budget_used > 100 or progress < 50:
                status = random.choice(["at_risk", "delayed"])

            project = {
                "project_id": f"PRJ-{random.randint(1000, 9999)}",
                "name": f"Project {chr(65 + i)}",
                "status": status,
                "priority": random.choice(priorities),
                "progress_pct": round(progress, 1),
                "budget_used_pct": round(budget_used, 1),
                "team_size": random.randint(3, 15),
                "deadline": (datetime.utcnow() + timedelta(days=random.randint(-30, 90))).isoformat(),
                "risks": random.randint(0, 5)
            }
            projects.append(project)

        # Estadísticas
        at_risk_count = len([p for p in projects if p["status"] in ["at_risk", "delayed"]])
        completed_count = len([p for p in projects if p["status"] == "completed"])

        alerts = []
        if at_risk_count > num_projects * 0.3:
            alerts.append(f"{at_risk_count} projects at risk or delayed")

        return {
            "source": "project_data",
            "total_projects": num_projects,
            "at_risk": at_risk_count,
            "completed": completed_count,
            "projects": projects,
            "alerts": alerts,
            "portfolio_health": "healthy" if at_risk_count <= 1 else "needs_attention",
            "timestamp": datetime.utcnow().isoformat()
        }


class ComplianceDataSource:
    """Fuente de datos de cumplimiento regulatorio"""

    def get_data(self, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Obtiene datos de cumplimiento"""
        logger.debug("Recopilando datos de cumplimiento")

        compliance_areas = [
            {"area": "Data Privacy", "score": random.uniform(80.0, 100.0), "issues": random.randint(0, 3)},
            {"area": "Financial Reporting", "score": random.uniform(85.0, 100.0), "issues": random.randint(0, 2)},
            {"area": "Health & Safety", "score": random.uniform(75.0, 100.0), "issues": random.randint(0, 5)},
            {"area": "Environmental", "score": random.uniform(70.0, 100.0), "issues": random.randint(0, 4)},
            {"area": "Labor Laws", "score": random.uniform(85.0, 100.0), "issues": random.randint(0, 2)}
        ]

        total_issues = sum(area["issues"] for area in compliance_areas)
        avg_score = sum(area["score"] for area in compliance_areas) / len(compliance_areas)

        alerts = []
        for area in compliance_areas:
            if area["score"] < 80.0:
                alerts.append(f"Low compliance score in {area['area']}")
            if area["issues"] > 3:
                alerts.append(f"Multiple issues in {area['area']}")

        return {
            "source": "compliance_data",
            "areas": compliance_areas,
            "total_issues": total_issues,
            "average_score": round(avg_score, 2),
            "alerts": alerts,
            "compliance_status": "compliant" if avg_score >= 85.0 and total_issues <= 5 else "needs_review",
            "next_audit": (datetime.utcnow() + timedelta(days=random.randint(30, 180))).isoformat(),
            "timestamp": datetime.utcnow().isoformat()
        }


# Funciones helper para usar con el agente Observe

def get_kpi_data(context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """Helper function para obtener KPIs"""
    source = KPIDataSource()
    return source.get_data(context)


def get_market_data(context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """Helper function para obtener datos de mercado"""
    source = MarketDataSource()
    return source.get_data(context)


def get_resource_data(context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """Helper function para obtener datos de recursos"""
    source = ResourceDataSource()
    return source.get_data(context)


def get_project_data(context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """Helper function para obtener datos de proyectos"""
    source = ProjectDataSource()
    return source.get_data(context)


def get_compliance_data(context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """Helper function para obtener datos de cumplimiento"""
    source = ComplianceDataSource()
    return source.get_data(context)
