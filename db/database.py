"""
Conexión y operaciones de base de datos
"""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, scoped_session
from db.models import Base, OODALoop, Observation, Risk, Opportunity, Decision, Action
import json
import logging
from typing import Dict, Any, Optional

logger = logging.getLogger(__name__)


class Database:
    """Clase para manejar conexión y operaciones de base de datos"""

    def __init__(self, db_url: str = "sqlite:///ooda_system.db"):
        """
        Inicializa conexión a base de datos

        Args:
            db_url: URL de conexión a la base de datos
        """
        self.engine = create_engine(db_url, echo=False)
        self.Session = scoped_session(sessionmaker(bind=self.engine))
        logger.info(f"Database inicializada: {db_url}")

    def create_tables(self):
        """Crea todas las tablas en la base de datos"""
        Base.metadata.create_all(self.engine)
        logger.info("Tablas creadas en base de datos")

    def drop_tables(self):
        """Elimina todas las tablas (usar con precaución)"""
        Base.metadata.drop_all(self.engine)
        logger.warning("Tablas eliminadas de base de datos")

    def save_loop_result(self, loop_result: Dict[str, Any]):
        """Guarda resultado completo de un ciclo OODA"""
        session = self.Session()
        try:
            # Crear registro del loop
            loop = OODALoop(
                loop_id=loop_result.get("loop_id"),
                start_time=loop_result.get("start_time"),
                end_time=loop_result.get("end_time"),
                duration_seconds=loop_result.get("duration_seconds"),
                status=loop_result.get("status"),
                success=1 if loop_result.get("success") else 0,
                overall_score=loop_result.get("summary", {}).get("overall_score"),
                context=loop_result.get("context"),
                dry_run=1 if loop_result.get("dry_run") else 0,
                observe_summary=loop_result.get("summary", {}).get("observe"),
                orient_summary=loop_result.get("summary", {}).get("orient"),
                decide_summary=loop_result.get("summary", {}).get("decide"),
                act_summary=loop_result.get("summary", {}).get("act"),
                full_result=json.dumps(loop_result, ensure_ascii=False)
            )
            session.add(loop)
            session.commit()
            logger.info(f"Loop {loop_result['loop_id']} guardado en base de datos")

        except Exception as e:
            session.rollback()
            logger.error(f"Error guardando loop en base de datos: {e}")
        finally:
            session.close()

    def get_loop_by_id(self, loop_id: str) -> Optional[Dict[str, Any]]:
        """Recupera un loop por ID"""
        session = self.Session()
        try:
            loop = session.query(OODALoop).filter_by(loop_id=loop_id).first()
            if loop and loop.full_result:
                return json.loads(loop.full_result)
            return None
        finally:
            session.close()

    def get_recent_loops(self, limit: int = 10) -> list:
        """Recupera loops recientes"""
        session = self.Session()
        try:
            loops = session.query(OODALoop).order_by(OODALoop.created_at.desc()).limit(limit).all()
            return [json.loads(loop.full_result) for loop in loops if loop.full_result]
        finally:
            session.close()

    def get_statistics(self) -> Dict[str, Any]:
        """Obtiene estadísticas de la base de datos"""
        session = self.Session()
        try:
            total_loops = session.query(OODALoop).count()
            successful_loops = session.query(OODALoop).filter_by(success=1).count()

            return {
                "total_loops": total_loops,
                "successful_loops": successful_loops,
                "failed_loops": total_loops - successful_loops
            }
        finally:
            session.close()
