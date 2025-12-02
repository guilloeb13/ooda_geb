"""
Tests para integración con IA (Ollama)
"""
import pytest
from ai.ollama_client import OllamaClient


def test_ollama_client_initialization():
    """Test de inicialización del cliente Ollama"""
    client = OllamaClient()
    assert client is not None
    assert client.base_url is not None


def test_ollama_availability():
    """Test de disponibilidad de Ollama"""
    client = OllamaClient()
    # Este test puede fallar si Ollama no está corriendo
    is_available = client.is_available()
    assert isinstance(is_available, bool)


@pytest.mark.skipif(not OllamaClient().is_available(), reason="Ollama not available")
def test_ollama_list_models():
    """Test de listado de modelos (solo si Ollama está disponible)"""
    client = OllamaClient()
    models = client.list_models()
    assert isinstance(models, list)


@pytest.mark.skipif(not OllamaClient().is_available(), reason="Ollama not available")
def test_ollama_query():
    """Test de query a Ollama (solo si está disponible)"""
    client = OllamaClient()
    response = client.query("Say hello", model="llama3", max_tokens=50)
    assert response is not None
    assert isinstance(response, str)
    assert len(response) > 0
