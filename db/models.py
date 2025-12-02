"""
Modelos de base de datos para el sistema OODA
"""
from sqlalchemy import Column, Integer, String, Float, DateTime, Text, JSON
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()


class OODALoop(Base):
    """Modelo para almacenar ciclos OODA completos"""
    __tablename__ = "ooda_loops"

    id = Column(Integer, primary_key=True, autoincrement=True)
    loop_id = Column(String(50), unique=True, nullable=False, index=True)
    start_time = Column(DateTime, nullable=False)
    end_time = Column(DateTime)
    duration_seconds = Column(Float)
    status = Column(String(20))  # completed, failed, aborted
    success = Column(Integer)  # 0 or 1
    overall_score = Column(Float)
    context = Column(JSON)
    dry_run = Column(Integer)  # 0 or 1

    # Resúmenes por fase
    observe_summary = Column(JSON)
    orient_summary = Column(JSON)
    decide_summary = Column(JSON)
    act_summary = Column(JSON)

    # Datos completos (opcional, para análisis detallado)
    full_result = Column(Text)  # JSON serializado

    created_at = Column(DateTime, default=datetime.utcnow)


class Observation(Base):
    """Modelo para observaciones individuales"""
    __tablename__ = "observations"

    id = Column(Integer, primary_key=True, autoincrement=True)
    loop_id = Column(String(50), index=True)
    timestamp = Column(DateTime, nullable=False)
    source_name = Column(String(100))
    data_quality = Column(Float)
    total_alerts = Column(Integer)
    total_anomalies = Column(Integer)
    raw_data = Column(Text)  # JSON serializado

    created_at = Column(DateTime, default=datetime.utcnow)


class Risk(Base):
    """Modelo para riesgos identificados"""
    __tablename__ = "risks"

    id = Column(Integer, primary_key=True, autoincrement=True)
    loop_id = Column(String(50), index=True)
    risk_id = Column(String(50))
    type = Column(String(50))
    severity = Column(String(20))
    description = Column(Text)
    probability = Column(String(20))
    impact = Column(String(20))
    priority_score = Column(Integer)
    mitigation = Column(Text)
    source = Column(String(100))
    timestamp = Column(DateTime, nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)


class Opportunity(Base):
    """Modelo para oportunidades identificadas"""
    __tablename__ = "opportunities"

    id = Column(Integer, primary_key=True, autoincrement=True)
    loop_id = Column(String(50), index=True)
    opportunity_id = Column(String(50))
    type = Column(String(50))
    description = Column(Text)
    potential_benefit = Column(String(20))
    effort_required = Column(String(20))
    priority_score = Column(Integer)
    recommended_action = Column(Text)
    timestamp = Column(DateTime, nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)


class Decision(Base):
    """Modelo para decisiones (COAs)"""
    __tablename__ = "decisions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    loop_id = Column(String(50), index=True)
    coa_id = Column(String(50))
    coa_name = Column(String(200))
    coa_type = Column(String(50))
    priority = Column(String(20))
    risk_level = Column(String(20))
    success_probability = Column(String(20))
    expected_impact = Column(String(20))
    overall_score = Column(Float)
    is_recommended = Column(Integer)  # 0 or 1
    coa_data = Column(Text)  # JSON serializado
    timestamp = Column(DateTime, nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)


class Action(Base):
    """Modelo para acciones ejecutadas"""
    __tablename__ = "actions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    loop_id = Column(String(50), index=True)
    action_id = Column(String(50))
    action_type = Column(String(50))
    description = Column(Text)
    status = Column(String(20))  # pending, in_progress, completed, failed
    priority = Column(String(20))
    sequence = Column(Integer)
    responsible = Column(String(100))
    start_time = Column(DateTime)
    end_time = Column(DateTime)
    success = Column(Integer)  # 0 or 1
    output = Column(Text)
    error = Column(Text)

    created_at = Column(DateTime, default=datetime.utcnow)
