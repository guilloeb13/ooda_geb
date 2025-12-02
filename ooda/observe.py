"""
Agente OBSERVE - Primera fase del ciclo OODA
Responsable de recopilar datos de múltiples fuentes y consolidar información
"""
import logging
from typing import Dict, Any, List, Optional
from datetime import datetime
import json

logger = logging.getLogger(__name__)


class ObserveAgent:
    """
    Agente responsable de la fase OBSERVE del ciclo OODA.
    Recopila datos de múltiples fuentes y los consolida.
    """

    def __init__(self, ollama_client=None):
        """
        Inicializa el agente Observe

        Args:
            ollama_client: Cliente de Ollama para análisis IA (opcional)
        """
        self.ollama_client = ollama_client
        self.data_sources = []
        self.observations = []
        logger.info("ObserveAgent inicializado")

    def register_data_source(self, source_name: str, source_callable):
        """
        Registra una fuente de datos

        Args:
            source_name: Nombre de la fuente
            source_callable: Función que retorna los datos
        """
        self.data_sources.append({
            "name": source_name,
            "callable": source_callable
        })
        logger.info(f"Fuente de datos registrada: {source_name}")

    def collect_data(self, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Recopila datos de todas las fuentes registradas

        Args:
            context: Contexto adicional para las fuentes de datos

        Returns:
            Dict con todos los datos recopilados
        """
        logger.info(f"Iniciando recopilación de datos de {len(self.data_sources)} fuentes")

        collected_data = {
            "timestamp": datetime.utcnow().isoformat(),
            "context": context or {},
            "sources": {},
            "metadata": {
                "total_sources": len(self.data_sources),
                "successful_sources": 0,
                "failed_sources": 0
            }
        }

        for source in self.data_sources:
            source_name = source["name"]
            source_callable = source["callable"]

            try:
                logger.debug(f"Recopilando de fuente: {source_name}")
                data = source_callable(context)
                collected_data["sources"][source_name] = {
                    "status": "success",
                    "data": data,
                    "timestamp": datetime.utcnow().isoformat()
                }
                collected_data["metadata"]["successful_sources"] += 1
                logger.debug(f"Fuente {source_name} recopilada exitosamente")

            except Exception as e:
                logger.error(f"Error recopilando de fuente {source_name}: {e}")
                collected_data["sources"][source_name] = {
                    "status": "error",
                    "error": str(e),
                    "timestamp": datetime.utcnow().isoformat()
                }
                collected_data["metadata"]["failed_sources"] += 1

        logger.info(
            f"Recopilación completada: {collected_data['metadata']['successful_sources']} "
            f"exitosas, {collected_data['metadata']['failed_sources']} fallidas"
        )

        return collected_data

    def normalize_data(self, raw_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Normaliza y estructura los datos recopilados

        Args:
            raw_data: Datos crudos recopilados

        Returns:
            Datos normalizados
        """
        logger.info("Normalizando datos recopilados")

        normalized = {
            "timestamp": raw_data.get("timestamp"),
            "operational_data": {},
            "tactical_data": {},
            "strategic_data": {},
            "alerts": [],
            "anomalies": [],
            "quality_metrics": {}
        }

        # Procesar cada fuente
        for source_name, source_data in raw_data.get("sources", {}).items():
            if source_data.get("status") == "success":
                data = source_data.get("data", {})

                # Clasificar datos según tipo
                if self._is_operational_data(source_name, data):
                    normalized["operational_data"][source_name] = data
                elif self._is_tactical_data(source_name, data):
                    normalized["tactical_data"][source_name] = data
                else:
                    normalized["strategic_data"][source_name] = data

                # Detectar alertas
                alerts = self._extract_alerts(source_name, data)
                normalized["alerts"].extend(alerts)

                # Detectar anomalías
                anomalies = self._detect_anomalies(source_name, data)
                normalized["anomalies"].extend(anomalies)

        # Métricas de calidad
        total_sources = len(raw_data.get("sources", {}))
        successful = raw_data.get("metadata", {}).get("successful_sources", 0)

        normalized["quality_metrics"] = {
            "data_completeness": (successful / total_sources * 100) if total_sources > 0 else 0,
            "total_alerts": len(normalized["alerts"]),
            "total_anomalies": len(normalized["anomalies"]),
            "data_freshness": "current"  # Podría calcularse comparando timestamps
        }

        logger.info(
            f"Normalización completada: {len(normalized['alerts'])} alertas, "
            f"{len(normalized['anomalies'])} anomalías"
        )

        return normalized

    def _is_operational_data(self, source_name: str, data: Dict[str, Any]) -> bool:
        """Determina si los datos son de tipo operacional"""
        operational_keywords = ["flight", "telemetry", "real_time", "current", "live"]
        return any(keyword in source_name.lower() for keyword in operational_keywords)

    def _is_tactical_data(self, source_name: str, data: Dict[str, Any]) -> bool:
        """Determina si los datos son de tipo táctico"""
        tactical_keywords = ["weather", "traffic", "notam", "short_term", "hourly"]
        return any(keyword in source_name.lower() for keyword in tactical_keywords)

    def _extract_alerts(self, source_name: str, data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Extrae alertas de los datos"""
        alerts = []

        # Buscar campo 'alerts' en los datos
        if isinstance(data, dict):
            if "alerts" in data and isinstance(data["alerts"], list):
                for alert in data["alerts"]:
                    alerts.append({
                        "source": source_name,
                        "alert": alert,
                        "timestamp": datetime.utcnow().isoformat(),
                        "severity": self._determine_severity(alert)
                    })

            # Buscar condiciones críticas
            if "status" in data and data["status"] in ["critical", "warning", "alert"]:
                alerts.append({
                    "source": source_name,
                    "alert": f"Estado crítico detectado: {data.get('status')}",
                    "timestamp": datetime.utcnow().isoformat(),
                    "severity": "high"
                })

        return alerts

    def _detect_anomalies(self, source_name: str, data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Detecta anomalías en los datos"""
        anomalies = []

        if isinstance(data, dict):
            # Buscar valores fuera de rango normal
            for key, value in data.items():
                if isinstance(value, (int, float)):
                    # Ejemplo: valores negativos inesperados
                    if "altitude" in key.lower() and value < 0:
                        anomalies.append({
                            "source": source_name,
                            "field": key,
                            "value": value,
                            "anomaly": "Valor negativo inesperado",
                            "timestamp": datetime.utcnow().isoformat()
                        })

                    # Valores extremadamente altos
                    if "temperature" in key.lower() and abs(value) > 100:
                        anomalies.append({
                            "source": source_name,
                            "field": key,
                            "value": value,
                            "anomaly": "Valor fuera de rango esperado",
                            "timestamp": datetime.utcnow().isoformat()
                        })

        return anomalies

    def _determine_severity(self, alert: Any) -> str:
        """Determina la severidad de una alerta"""
        if isinstance(alert, dict):
            return alert.get("severity", "medium")

        alert_str = str(alert).lower()
        if any(word in alert_str for word in ["critical", "emergency", "urgent"]):
            return "high"
        elif any(word in alert_str for word in ["warning", "caution"]):
            return "medium"
        else:
            return "low"

    def analyze_with_ai(
        self,
        normalized_data: Dict[str, Any],
        context: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Analiza los datos observados usando IA

        Args:
            normalized_data: Datos normalizados
            context: Contexto adicional

        Returns:
            Análisis generado por IA
        """
        if not self.ollama_client:
            logger.warning("Cliente Ollama no disponible, saltando análisis IA")
            return {
                "ai_analysis": "No disponible - Cliente Ollama no configurado",
                "recommendations": []
            }

        logger.info("Iniciando análisis IA de datos observados")

        try:
            # Cargar prompt template
            prompt_template = self._load_prompt_template()

            # Preparar datos para el prompt
            data_summary = self._prepare_data_summary(normalized_data)

            # Construir prompt
            prompt = prompt_template.format(
                data_sources=", ".join(normalized_data.get("operational_data", {}).keys()),
                raw_data=json.dumps(data_summary, indent=2),
                sector=context.get("sector", "Aviación") if context else "Aviación",
                operation_type=context.get("operation_type", "General") if context else "General",
                priorities=context.get("priorities", "Seguridad, Eficiencia") if context else "Seguridad, Eficiencia"
            )

            # Ejecutar análisis IA
            analysis = self.ollama_client.query(
                prompt=prompt,
                model=context.get("model", "llama3") if context else "llama3",
                temperature=0.3  # Más determinístico para análisis
            )

            logger.info("Análisis IA completado")

            return {
                "ai_analysis": analysis,
                "model_used": context.get("model", "llama3") if context else "llama3",
                "timestamp": datetime.utcnow().isoformat(),
                "prompt_length": len(prompt),
                "response_length": len(analysis)
            }

        except Exception as e:
            logger.error(f"Error en análisis IA: {e}")
            return {
                "ai_analysis": f"Error: {str(e)}",
                "error": True
            }

    def _load_prompt_template(self) -> str:
        """Carga el template de prompt para OBSERVE"""
        try:
            with open("ai/prompts/observe_prompt.txt", "r", encoding="utf-8") as f:
                return f.read()
        except FileNotFoundError:
            logger.warning("Prompt template no encontrado, usando template por defecto")
            return """Analiza los siguientes datos operacionales:

DATOS: {raw_data}

Proporciona:
1. Resumen ejecutivo
2. Hallazgos clave
3. Anomalías detectadas
4. Recomendaciones
"""

    def _prepare_data_summary(self, normalized_data: Dict[str, Any]) -> Dict[str, Any]:
        """Prepara un resumen de datos para el análisis IA"""
        return {
            "operational_data_sources": len(normalized_data.get("operational_data", {})),
            "tactical_data_sources": len(normalized_data.get("tactical_data", {})),
            "strategic_data_sources": len(normalized_data.get("strategic_data", {})),
            "total_alerts": len(normalized_data.get("alerts", [])),
            "total_anomalies": len(normalized_data.get("anomalies", [])),
            "quality_score": normalized_data.get("quality_metrics", {}).get("data_completeness", 0),
            "critical_alerts": [a for a in normalized_data.get("alerts", []) if a.get("severity") == "high"],
            "sample_data": {
                "operational": list(normalized_data.get("operational_data", {}).keys()),
                "tactical": list(normalized_data.get("tactical_data", {}).keys())
            }
        }

    def execute(self, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Ejecuta la fase OBSERVE completa

        Args:
            context: Contexto de ejecución

        Returns:
            Resultado completo de la fase OBSERVE
        """
        logger.info("=== INICIANDO FASE OBSERVE ===")

        # 1. Recopilar datos
        raw_data = self.collect_data(context)

        # 2. Normalizar datos
        normalized_data = self.normalize_data(raw_data)

        # 3. Análisis IA (si está disponible)
        ai_analysis = self.analyze_with_ai(normalized_data, context)

        # 4. Compilar resultado
        result = {
            "phase": "OBSERVE",
            "timestamp": datetime.utcnow().isoformat(),
            "raw_data": raw_data,
            "normalized_data": normalized_data,
            "ai_analysis": ai_analysis,
            "summary": {
                "total_sources": len(self.data_sources),
                "successful_sources": raw_data.get("metadata", {}).get("successful_sources", 0),
                "total_alerts": len(normalized_data.get("alerts", [])),
                "total_anomalies": len(normalized_data.get("anomalies", [])),
                "data_quality": normalized_data.get("quality_metrics", {}).get("data_completeness", 0)
            },
            "ready_for_orient": True
        }

        logger.info("=== FASE OBSERVE COMPLETADA ===")
        logger.info(f"Resumen: {result['summary']}")

        self.observations.append(result)

        return result

    def get_latest_observation(self) -> Optional[Dict[str, Any]]:
        """Retorna la última observación realizada"""
        if self.observations:
            return self.observations[-1]
        return None

    def get_observation_history(self, limit: int = 10) -> List[Dict[str, Any]]:
        """
        Retorna historial de observaciones

        Args:
            limit: Número máximo de observaciones a retornar

        Returns:
            Lista de observaciones
        """
        return self.observations[-limit:]
