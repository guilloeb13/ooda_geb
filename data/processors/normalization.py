"""
Procesadores de normalización de datos
"""
from typing import Dict, Any, List
import logging

logger = logging.getLogger(__name__)


def normalize_numeric_value(value: float, min_val: float, max_val: float) -> float:
    """Normaliza un valor numérico a rango 0-1"""
    if max_val == min_val:
        return 0.5
    return (value - min_val) / (max_val - min_val)


def normalize_percentage(value: float) -> float:
    """Normaliza un porcentaje a rango 0-1"""
    return max(0.0, min(1.0, value / 100.0))


def normalize_alert_severity(severity: str) -> float:
    """Convierte severidad de alerta a valor numérico"""
    severity_map = {
        "low": 0.2,
        "info": 0.2,
        "medium": 0.5,
        "caution": 0.5,
        "warning": 0.5,
        "high": 0.8,
        "critical": 1.0,
        "emergency": 1.0
    }
    return severity_map.get(severity.lower(), 0.5)


def standardize_timestamp(timestamp_str: str) -> str:
    """Estandariza formatos de timestamp"""
    from datetime import datetime
    try:
        dt = datetime.fromisoformat(timestamp_str)
        return dt.isoformat()
    except:
        return datetime.utcnow().isoformat()
