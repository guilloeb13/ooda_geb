"""
Tests para el ciclo OODA
"""
import pytest
from ooda.loop_manager import OODALoopManager
from ooda.observe import ObserveAgent
from ooda.orient import OrientAgent
from ooda.decide import DecideAgent
from ooda.act import ActAgent
from data.sources import flight_data


def test_observe_agent():
    """Test del agente Observe"""
    agent = ObserveAgent()
    agent.register_data_source("test_source", lambda ctx: {"test": "data"})

    result = agent.execute()

    assert result is not None
    assert result["phase"] == "OBSERVE"
    assert result["ready_for_orient"] is True
    assert "summary" in result


def test_orient_agent():
    """Test del agente Orient"""
    agent = OrientAgent()

    # Crear observaciones simuladas
    observations = {
        "phase": "OBSERVE",
        "ready_for_orient": True,
        "normalized_data": {
            "alerts": [],
            "anomalies": [],
            "quality_metrics": {"data_completeness": 95.0}
        },
        "summary": {"total_alerts": 0, "total_anomalies": 0}
    }

    result = agent.execute(observations)

    assert result is not None
    assert result["phase"] == "ORIENT"
    assert result["ready_for_decide"] is True
    assert "risks" in result
    assert "opportunities" in result


def test_decide_agent():
    """Test del agente Decide"""
    agent = DecideAgent()

    # Crear orientación simulada
    orientation = {
        "phase": "ORIENT",
        "ready_for_decide": True,
        "risks": [],
        "opportunities": [],
        "situational_awareness": {"overall_status": "normal"}
    }

    result = agent.execute(orientation)

    assert result is not None
    assert result["phase"] == "DECIDE"
    assert result["ready_for_act"] is True
    assert "coas_generated" in result
    assert len(result["coas_generated"]) > 0


def test_act_agent():
    """Test del agente Act"""
    agent = ActAgent()

    # Crear decisión simulada
    decision = {
        "phase": "DECIDE",
        "ready_for_act": True,
        "recommendation": {
            "recommended_coa": {
                "coa_id": "COA-01",
                "name": "Test COA",
                "type": "monitoring",
                "resources_required": []
            }
        }
    }

    result = agent.execute(decision, dry_run=True)

    assert result is not None
    assert result["phase"] == "ACT"
    assert "execution_plan" in result
    assert "execution_results" in result


def test_full_loop():
    """Test del ciclo OODA completo"""
    loop_manager = OODALoopManager()

    # Registrar fuentes de datos de prueba
    loop_manager.register_data_source("flight_data", flight_data.get_flight_data)
    loop_manager.register_data_source("weather_data", flight_data.get_weather_data)

    # Ejecutar ciclo completo en modo dry_run
    result = loop_manager.run_full_loop(dry_run=True)

    assert result is not None
    assert "loop_id" in result
    assert result["status"] in ["completed", "failed"]
    assert "phases" in result
    assert "observe" in result["phases"]
    assert "orient" in result["phases"]
    assert "decide" in result["phases"]
    assert "act" in result["phases"]
    assert "summary" in result


def test_data_sources():
    """Test de fuentes de datos"""
    # Test flight data
    flight_data_result = flight_data.get_flight_data()
    assert flight_data_result is not None
    assert "source" in flight_data_result
    assert "flights" in flight_data_result

    # Test weather data
    weather_data_result = flight_data.get_weather_data()
    assert weather_data_result is not None
    assert "source" in weather_data_result
    assert "reports" in weather_data_result
