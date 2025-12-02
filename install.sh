#!/bin/bash
# Script de instalación completa de AERO-OODA-IA

set -e

echo "======================================================================="
echo "       AERO-OODA-IA System - Instalación Completa"
echo "======================================================================="
echo ""

# Colores para output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Función para imprimir con color
print_success() {
    echo -e "${GREEN}✓${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}⚠${NC} $1"
}

print_error() {
    echo -e "${RED}✗${NC} $1"
}

# 1. Verificar Python
echo "1. Verificando Python..."
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version)
    print_success "Python encontrado: $PYTHON_VERSION"
else
    print_error "Python 3 no encontrado. Por favor instala Python 3.11+"
    exit 1
fi

# 2. Crear entorno virtual
echo ""
echo "2. Creando entorno virtual..."
if [ -d "venv" ]; then
    print_warning "Entorno virtual ya existe, omitiendo..."
else
    python3 -m venv venv
    print_success "Entorno virtual creado"
fi

# 3. Activar entorno virtual
echo ""
echo "3. Activando entorno virtual..."
source venv/bin/activate
print_success "Entorno virtual activado"

# 4. Actualizar pip
echo ""
echo "4. Actualizando pip..."
pip install --upgrade pip > /dev/null 2>&1
print_success "pip actualizado"

# 5. Instalar dependencias
echo ""
echo "5. Instalando dependencias..."
pip install -r infra/requirements.txt
print_success "Dependencias instaladas"

# 6. Verificar Ollama
echo ""
echo "6. Verificando Ollama..."
if command -v ollama &> /dev/null; then
    print_success "Ollama instalado"

    # Verificar si está corriendo
    if curl -s http://localhost:11434/api/tags > /dev/null 2>&1; then
        print_success "Ollama está corriendo"
    else
        print_warning "Ollama instalado pero no está corriendo"
        echo "   Ejecuta: ollama serve"
    fi
else
    print_warning "Ollama no encontrado"
    echo ""
    echo "   Para instalar Ollama:"
    echo "   curl -fsSL https://ollama.com/install.sh | sh"
    echo ""
fi

# 7. Verificar modelo llama3
echo ""
echo "7. Verificando modelo llama3..."
if ollama list 2>/dev/null | grep -q "llama3"; then
    print_success "Modelo llama3 disponible"
else
    print_warning "Modelo llama3 no encontrado"
    read -p "¿Descargar modelo llama3 ahora? (s/n): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[SsYy]$ ]]; then
        echo "   Descargando llama3 (esto puede tomar varios minutos)..."
        ollama pull llama3
        print_success "Modelo llama3 descargado"
    fi
fi

# 8. Crear directorios necesarios
echo ""
echo "8. Creando directorios..."
mkdir -p logs data
print_success "Directorios creados"

# 9. Copiar archivo de configuración
echo ""
echo "9. Configurando archivo de entorno..."
if [ ! -f ".env" ]; then
    cp .env.example .env
    print_success "Archivo .env creado"
else
    print_warning "Archivo .env ya existe"
fi

# 10. Verificar Docker (opcional)
echo ""
echo "10. Verificando Docker (opcional)..."
if command -v docker &> /dev/null; then
    print_success "Docker instalado"
    if command -v docker-compose &> /dev/null; then
        print_success "Docker Compose instalado"
    fi
else
    print_warning "Docker no encontrado (opcional para contenedores)"
fi

# Resumen
echo ""
echo "======================================================================="
echo "                    INSTALACIÓN COMPLETADA"
echo "======================================================================="
echo ""
print_success "Sistema AERO-OODA-IA instalado correctamente"
echo ""
echo "Próximos pasos:"
echo ""
echo "1. Si Ollama no está corriendo:"
echo "   ollama serve"
echo ""
echo "2. Iniciar el sistema:"
echo "   ./quickstart.sh"
echo ""
echo "   O manualmente:"
echo "   source venv/bin/activate"
echo "   python -m uvicorn api.main:app --reload"
echo ""
echo "3. Acceder a:"
echo "   - API: http://localhost:8000"
echo "   - Docs: http://localhost:8000/docs"
echo ""
echo "4. Ejecutar tests:"
echo "   ./run_tests.sh"
echo ""
echo "5. Ejemplo de uso:"
echo "   python example_usage.py"
echo ""
echo "======================================================================="
