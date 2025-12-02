"""
Fuentes de datos aeronáuticos
Simula recopilación de datos de vuelos, clima, NOTAM, telemetría, etc.
"""
import random
from typing import Dict, Any, Optional, List
from datetime import datetime, timedelta
import logging

logger = logging.getLogger(__name__)


class FlightDataSource:
    """Fuente de datos de telemetría de vuelos"""

    def __init__(self):
        self.aircraft_fleet = [
            {"registration": "N123AA", "type": "A320", "status": "active"},
            {"registration": "N456BB", "type": "B737", "status": "active"},
            {"registration": "N789CC", "type": "A320", "status": "maintenance"},
            {"registration": "EC-HUB", "type": "B737", "status": "active"},
            {"registration": "EC-JKL", "type": "A321", "status": "active"}
        ]

    def get_data(self, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Obtiene datos de telemetría de vuelos"""
        logger.debug("Recopilando datos de vuelos")

        active_flights = []
        for aircraft in self.aircraft_fleet:
            if aircraft["status"] == "active" and random.random() > 0.3:
                flight = {
                    "registration": aircraft["registration"],
                    "aircraft_type": aircraft["type"],
                    "flight_number": f"AA{random.randint(100, 999)}",
                    "altitude": random.randint(25000, 39000),
                    "speed": random.randint(420, 520),
                    "heading": random.randint(0, 359),
                    "latitude": random.uniform(35.0, 45.0),
                    "longitude": random.uniform(-10.0, 5.0),
                    "fuel_remaining": random.uniform(3000, 15000),
                    "eta_minutes": random.randint(30, 180),
                    "status": random.choice(["cruise", "climb", "descent"]),
                    "timestamp": datetime.utcnow().isoformat()
                }
                active_flights.append(flight)

        return {
            "source": "flight_telemetry",
            "total_fleet": len(self.aircraft_fleet),
            "active_flights": len(active_flights),
            "flights": active_flights,
            "timestamp": datetime.utcnow().isoformat()
        }


class WeatherDataSource:
    """Fuente de datos meteorológicos (METAR/TAF simulado)"""

    def __init__(self):
        self.airports = ["LEMD", "LEBL", "LEAL", "LEMG", "LEPA"]

    def get_data(self, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Obtiene datos meteorológicos"""
        logger.debug("Recopilando datos meteorológicos")

        weather_reports = []
        for airport in self.airports:
            # Simular condiciones meteorológicas
            visibility = random.randint(1000, 10000)
            ceiling = random.randint(500, 5000) if random.random() > 0.7 else 9999
            wind_speed = random.randint(5, 40)

            conditions = "VFR"
            alerts = []

            if visibility < 5000 or ceiling < 1000:
                conditions = "IFR"
                alerts.append("IMC conditions")

            if wind_speed > 25:
                alerts.append("Strong winds")

            # Fenómenos meteorológicos
            phenomena = []
            if random.random() > 0.8:
                phenomena.append(random.choice(["RA", "TS", "BR", "FG"]))

            weather_reports.append({
                "airport": airport,
                "type": "METAR",
                "visibility": visibility,
                "ceiling": ceiling,
                "wind_speed": wind_speed,
                "wind_direction": random.randint(0, 359),
                "temperature": random.randint(-5, 35),
                "dewpoint": random.randint(-10, 25),
                "qnh": random.randint(990, 1030),
                "conditions": conditions,
                "phenomena": phenomena,
                "alerts": alerts,
                "timestamp": datetime.utcnow().isoformat()
            })

        return {
            "source": "weather_data",
            "reports": weather_reports,
            "timestamp": datetime.utcnow().isoformat()
        }


class NOTAMDataSource:
    """Fuente de NOTAMs (Notices to Airmen)"""

    def get_data(self, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Obtiene NOTAMs activos"""
        logger.debug("Recopilando NOTAMs")

        notam_types = [
            "RWY closure",
            "Navaid outage",
            "Airspace restriction",
            "Military exercise",
            "Construction work"
        ]

        active_notams = []
        num_notams = random.randint(0, 5)

        for i in range(num_notams):
            notam = {
                "notam_id": f"A{random.randint(1000, 9999)}/24",
                "type": random.choice(notam_types),
                "location": random.choice(["LEMD", "LEBL", "LEAL", "LEMG"]),
                "description": f"Simulated NOTAM - {random.choice(notam_types)}",
                "effective": (datetime.utcnow() - timedelta(hours=random.randint(1, 48))).isoformat(),
                "expires": (datetime.utcnow() + timedelta(hours=random.randint(1, 72))).isoformat(),
                "severity": random.choice(["info", "caution", "warning"]),
                "timestamp": datetime.utcnow().isoformat()
            }
            active_notams.append(notam)

        return {
            "source": "notam_data",
            "active_notams": len(active_notams),
            "notams": active_notams,
            "timestamp": datetime.utcnow().isoformat()
        }


class ADSBDataSource:
    """Fuente de datos ADS-B (tráfico aéreo)"""

    def get_data(self, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Obtiene datos de tráfico aéreo"""
        logger.debug("Recopilando datos ADS-B")

        traffic_count = random.randint(50, 200)

        nearby_traffic = []
        for i in range(min(10, traffic_count)):  # Solo retornar 10 más cercanos
            nearby_traffic.append({
                "callsign": f"AAL{random.randint(100, 999)}",
                "altitude": random.randint(20000, 40000),
                "speed": random.randint(400, 550),
                "distance_nm": random.uniform(5.0, 50.0),
                "bearing": random.randint(0, 359),
                "vertical_rate": random.randint(-2000, 2000),
                "squawk": f"{random.randint(1000, 7777)}",
                "timestamp": datetime.utcnow().isoformat()
            })

        return {
            "source": "adsb_traffic",
            "total_traffic": traffic_count,
            "nearby_aircraft": len(nearby_traffic),
            "traffic": nearby_traffic,
            "density": "high" if traffic_count > 150 else "medium" if traffic_count > 100 else "low",
            "timestamp": datetime.utcnow().isoformat()
        }


class MaintenanceDataSource:
    """Fuente de datos de mantenimiento de aeronaves"""

    def get_data(self, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Obtiene datos de mantenimiento"""
        logger.debug("Recopilando datos de mantenimiento")

        maintenance_items = []

        # Simular algunos items de mantenimiento
        num_items = random.randint(1, 8)

        statuses = ["scheduled", "in_progress", "completed", "overdue"]
        types = ["A-Check", "B-Check", "C-Check", "Line Maintenance", "Component Replacement"]
        priorities = ["low", "medium", "high", "critical"]

        for i in range(num_items):
            item = {
                "item_id": f"MX-{random.randint(1000, 9999)}",
                "aircraft": f"N{random.randint(100, 999)}AA",
                "type": random.choice(types),
                "status": random.choice(statuses),
                "priority": random.choice(priorities),
                "scheduled_date": (datetime.utcnow() + timedelta(days=random.randint(-10, 30))).isoformat(),
                "estimated_duration_hours": random.randint(2, 48),
                "parts_available": random.choice([True, False]),
                "technician_assigned": random.choice([True, False]),
                "timestamp": datetime.utcnow().isoformat()
            }

            # Generar alertas para mantenimiento crítico o atrasado
            if item["priority"] == "critical" or item["status"] == "overdue":
                item["alert"] = f"Critical maintenance required: {item['type']}"

            maintenance_items.append(item)

        # Calcular alertas
        alerts = [item.get("alert") for item in maintenance_items if "alert" in item]

        return {
            "source": "maintenance_data",
            "total_items": len(maintenance_items),
            "items": maintenance_items,
            "alerts": alerts,
            "critical_count": len([i for i in maintenance_items if i["priority"] == "critical"]),
            "overdue_count": len([i for i in maintenance_items if i["status"] == "overdue"]),
            "timestamp": datetime.utcnow().isoformat()
        }


class OperationsDataSource:
    """Fuente de datos operacionales generales"""

    def get_data(self, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Obtiene datos operacionales"""
        logger.debug("Recopilando datos operacionales")

        # Simular métricas operacionales
        on_time_performance = random.uniform(75.0, 98.0)
        fuel_efficiency = random.uniform(85.0, 100.0)
        load_factor = random.uniform(70.0, 95.0)

        return {
            "source": "operations",
            "metrics": {
                "on_time_performance_pct": round(on_time_performance, 2),
                "fuel_efficiency_pct": round(fuel_efficiency, 2),
                "load_factor_pct": round(load_factor, 2),
                "flights_today": random.randint(50, 150),
                "flights_delayed": random.randint(0, 15),
                "flights_cancelled": random.randint(0, 3),
                "crew_availability_pct": random.uniform(85.0, 100.0)
            },
            "status": "normal" if on_time_performance > 85 else "degraded",
            "alerts": [] if on_time_performance > 85 else ["On-time performance below target"],
            "timestamp": datetime.utcnow().isoformat()
        }


# Funciones helper para usar con el agente Observe

def get_flight_data(context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """Helper function para obtener datos de vuelos"""
    source = FlightDataSource()
    return source.get_data(context)


def get_weather_data(context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """Helper function para obtener datos meteorológicos"""
    source = WeatherDataSource()
    return source.get_data(context)


def get_notam_data(context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """Helper function para obtener NOTAMs"""
    source = NOTAMDataSource()
    return source.get_data(context)


def get_adsb_data(context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """Helper function para obtener datos ADS-B"""
    source = ADSBDataSource()
    return source.get_data(context)


def get_maintenance_data(context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """Helper function para obtener datos de mantenimiento"""
    source = MaintenanceDataSource()
    return source.get_data(context)


def get_operations_data(context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """Helper function para obtener datos operacionales"""
    source = OperationsDataSource()
    return source.get_data(context)
