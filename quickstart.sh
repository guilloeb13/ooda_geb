#!/bin/bash
# Script de inicio rápido para AERO-OODA-IA

echo "=========================================="
echo "AERO-OODA-IA System - Quick Start"
echo "=========================================="

# Verificar si Ollama está corriendo
echo ""
echo "1. Verificando Ollama..."
if curl -s http://localhost:11434/api/tags > /dev/null 2>&1; then
    echo "✓ Ollama está corriendo"
else
    echo "⚠ Ollama no detectado. Iniciando..."
    echo "  Ejecuta: ollama serve"
    echo "  En otra terminal"
fi

# Verificar si el modelo está descargado
echo ""
echo "2. Verificando modelo llama3..."
if ollama list | grep -q "llama3"; then
    echo "✓ Modelo llama3 disponible"
else
    echo "⚠ Descargando modelo llama3..."
    ollama pull llama3
fi

# Crear entorno virtual si no existe
echo ""
echo "3. Configurando entorno Python..."
if [ ! -d "venv" ]; then
    echo "  Creando entorno virtual..."
    python3 -m venv venv
fi

echo "  Activando entorno virtual..."
source venv/bin/activate

echo "  Instalando dependencias..."
pip install -q -r infra/requirements.txt

# Iniciar la aplicación
echo ""
echo "4. Iniciando AERO-OODA-IA System..."
echo ""
echo "=========================================="
echo "Sistema iniciado en:"
echo "  API: http://localhost:8000"
echo "  Docs: http://localhost:8000/docs"
echo "=========================================="
echo ""

python -m uvicorn api.main:app --reload
