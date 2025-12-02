#!/bin/bash
# Script para ejecutar tests

echo "=========================================="
echo "AERO-OODA-IA System - Test Suite"
echo "=========================================="

# Activar entorno virtual si existe
if [ -d "venv" ]; then
    source venv/bin/activate
fi

# Ejecutar tests
echo ""
echo "Ejecutando tests..."
pytest tests/ -v --tb=short

echo ""
echo "=========================================="
echo "Tests completados"
echo "=========================================="
