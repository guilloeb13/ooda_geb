"""
Cliente para integración con Ollama API
Permite ejecutar modelos de IA local (LLaMA3, Mistral, Qwen, etc.)
"""
import requests
import logging
import json
from typing import Dict, Any, Optional, List
import time

logger = logging.getLogger(__name__)


class OllamaClient:
    """Cliente para interactuar con la API de Ollama"""

    def __init__(self, base_url: str = "http://localhost:11434", timeout: int = 120):
        """
        Inicializa el cliente Ollama

        Args:
            base_url: URL base del servidor Ollama
            timeout: Timeout para las peticiones en segundos
        """
        self.base_url = base_url
        self.timeout = timeout
        logger.info(f"Inicializando OllamaClient con base_url={base_url}")

    def is_available(self) -> bool:
        """
        Verifica si el servidor Ollama está disponible

        Returns:
            bool: True si está disponible, False en caso contrario
        """
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=5)
            return response.status_code == 200
        except Exception as e:
            logger.warning(f"Ollama no disponible: {e}")
            return False

    def list_models(self) -> List[str]:
        """
        Lista todos los modelos disponibles en Ollama

        Returns:
            List[str]: Lista de nombres de modelos
        """
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=10)
            response.raise_for_status()
            data = response.json()
            models = [model['name'] for model in data.get('models', [])]
            logger.info(f"Modelos disponibles: {models}")
            return models
        except Exception as e:
            logger.error(f"Error listando modelos: {e}")
            return []

    def query(
        self,
        prompt: str,
        model: str = "llama3",
        system_prompt: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: int = 2000,
        stream: bool = False
    ) -> str:
        """
        Ejecuta una consulta al modelo de IA

        Args:
            prompt: Texto del prompt a enviar
            model: Nombre del modelo a usar (llama3, mistral, qwen, etc.)
            system_prompt: Prompt de sistema opcional
            temperature: Temperatura para generación (0.0-1.0)
            max_tokens: Máximo número de tokens a generar
            stream: Si debe hacer streaming de la respuesta

        Returns:
            str: Respuesta generada por el modelo
        """
        start_time = time.time()
        logger.info(f"Ejecutando query con modelo={model}, prompt_length={len(prompt)}")

        try:
            # Preparar el payload
            payload = {
                "model": model,
                "prompt": prompt,
                "stream": stream,
                "options": {
                    "temperature": temperature,
                    "num_predict": max_tokens
                }
            }

            if system_prompt:
                payload["system"] = system_prompt

            # Hacer la petición
            response = requests.post(
                f"{self.base_url}/api/generate",
                json=payload,
                timeout=self.timeout,
                stream=stream
            )
            response.raise_for_status()

            # Procesar respuesta
            if stream:
                # Modo streaming (para futuras implementaciones)
                full_response = ""
                for line in response.iter_lines():
                    if line:
                        chunk = json.loads(line)
                        if 'response' in chunk:
                            full_response += chunk['response']
                result = full_response
            else:
                # Modo normal
                data = response.json()
                result = data.get('response', '')

            elapsed = time.time() - start_time
            logger.info(f"Query completada en {elapsed:.2f}s, response_length={len(result)}")

            return result

        except requests.exceptions.Timeout:
            logger.error(f"Timeout ejecutando query con modelo {model}")
            return f"[ERROR: Timeout después de {self.timeout}s]"
        except requests.exceptions.RequestException as e:
            logger.error(f"Error en petición HTTP: {e}")
            return f"[ERROR: {str(e)}]"
        except Exception as e:
            logger.error(f"Error inesperado en query: {e}")
            return f"[ERROR: {str(e)}]"

    def query_with_context(
        self,
        prompt: str,
        context: Dict[str, Any],
        model: str = "llama3",
        system_prompt: Optional[str] = None
    ) -> str:
        """
        Ejecuta una consulta incorporando contexto adicional

        Args:
            prompt: Texto del prompt
            context: Diccionario con contexto adicional
            model: Modelo a usar
            system_prompt: Prompt de sistema

        Returns:
            str: Respuesta del modelo
        """
        # Construir prompt enriquecido con contexto
        context_str = json.dumps(context, indent=2, ensure_ascii=False)
        enriched_prompt = f"""CONTEXTO:
{context_str}

INSTRUCCIÓN:
{prompt}
"""

        return self.query(enriched_prompt, model, system_prompt)

    def analyze_data(
        self,
        data: Dict[str, Any],
        analysis_type: str,
        model: str = "llama3"
    ) -> Dict[str, Any]:
        """
        Analiza datos estructurados y retorna análisis estructurado

        Args:
            data: Datos a analizar
            analysis_type: Tipo de análisis (trends, risks, opportunities, etc.)
            model: Modelo a usar

        Returns:
            Dict con el análisis
        """
        prompts = {
            "trends": "Identifica tendencias clave, patrones y anomalías en los datos.",
            "risks": "Identifica riesgos potenciales, amenazas y vulnerabilidades.",
            "opportunities": "Identifica oportunidades de mejora, optimización y ventajas.",
            "summary": "Genera un resumen ejecutivo de la información más relevante.",
            "recommendations": "Genera recomendaciones accionables basadas en los datos."
        }

        prompt = prompts.get(analysis_type, "Analiza los siguientes datos:")

        full_prompt = f"""{prompt}

DATOS:
{json.dumps(data, indent=2, ensure_ascii=False)}

Proporciona un análisis detallado, estructurado y accionable.
"""

        response = self.query(full_prompt, model)

        return {
            "analysis_type": analysis_type,
            "model_used": model,
            "input_data": data,
            "analysis": response,
            "timestamp": time.time()
        }

    def generate_coas(
        self,
        situation: str,
        constraints: List[str],
        objectives: List[str],
        model: str = "llama3",
        num_coas: int = 3
    ) -> List[Dict[str, Any]]:
        """
        Genera Cursos de Acción (COAs) basados en una situación

        Args:
            situation: Descripción de la situación actual
            constraints: Lista de restricciones
            objectives: Lista de objetivos
            model: Modelo a usar
            num_coas: Número de COAs a generar

        Returns:
            Lista de COAs con descripción, pros, contras y prioridad
        """
        prompt = f"""Eres un experto en toma de decisiones estratégicas siguiendo la metodología OODA Loop.

SITUACIÓN ACTUAL:
{situation}

RESTRICCIONES:
{chr(10).join(f"- {c}" for c in constraints)}

OBJETIVOS:
{chr(10).join(f"- {o}" for o in objectives)}

Genera exactamente {num_coas} Cursos de Acción (COAs) diferentes.

Para cada COA proporciona:
1. Nombre del COA
2. Descripción detallada
3. Pros (ventajas)
4. Contras (desventajas)
5. Nivel de prioridad (Alta/Media/Baja)
6. Nivel de riesgo (Alto/Medio/Bajo)
7. Recursos necesarios

Formato de respuesta en JSON array.
"""

        response = self.query(prompt, model, temperature=0.8, max_tokens=3000)

        # Intentar parsear como JSON, si falla retornar estructura básica
        try:
            # Buscar JSON en la respuesta
            json_start = response.find('[')
            json_end = response.rfind(']') + 1
            if json_start != -1 and json_end > json_start:
                json_str = response[json_start:json_end]
                coas = json.loads(json_str)
                return coas
        except:
            pass

        # Si no se puede parsear, retornar el texto como un solo COA
        return [{
            "name": f"COA-{i+1}",
            "description": response,
            "pros": ["Análisis generado por IA"],
            "cons": ["Requiere validación manual"],
            "priority": "Media",
            "risk": "Medio",
            "resources": ["Por determinar"]
        } for i in range(num_coas)]

    def sentiment_analysis(self, text: str, model: str = "llama3") -> Dict[str, Any]:
        """
        Analiza el sentimiento de un texto

        Args:
            text: Texto a analizar
            model: Modelo a usar

        Returns:
            Dict con análisis de sentimiento
        """
        prompt = f"""Analiza el sentimiento del siguiente texto y clasifícalo como:
- Positivo
- Neutral
- Negativo

Proporciona también una puntuación de confianza (0-100%) y los aspectos clave que determinan el sentimiento.

TEXTO:
{text}

Responde en formato JSON con las claves: sentiment, confidence, key_aspects
"""

        response = self.query(prompt, model, temperature=0.3)

        # Intentar extraer JSON
        try:
            json_start = response.find('{')
            json_end = response.rfind('}') + 1
            if json_start != -1 and json_end > json_start:
                return json.loads(response[json_start:json_end])
        except:
            pass

        return {
            "sentiment": "Neutral",
            "confidence": 50,
            "key_aspects": [response],
            "raw_response": response
        }
