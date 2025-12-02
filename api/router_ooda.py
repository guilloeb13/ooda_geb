"""
Routers de API para operaciones OODA
"""
from fastapi import APIRouter, HTTPException, BackgroundTasks
from api.schemas import ContextRequest, LoopResponse, PhaseResponse, ReportResponse
from typing import Optional
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/ooda", tags=["OODA"])

# Variable global para el loop manager (se inicializa en main.py)
loop_manager = None


def set_loop_manager(manager):
    """Establece el loop manager para los endpoints"""
    global loop_manager
    loop_manager = manager


@router.post("/start_loop", response_model=LoopResponse)
async def start_loop(context: Optional[ContextRequest] = None):
    """Inicia un ciclo OODA completo"""
    if loop_manager is None:
        raise HTTPException(status_code=500, detail="Loop manager not initialized")

    try:
        context_dict = context.dict() if context else {}
        result = loop_manager.run_full_loop(context=context_dict, dry_run=context_dict.get("dry_run", False))

        return LoopResponse(
            loop_id=result["loop_id"],
            status=result["status"],
            duration_seconds=result["duration_seconds"],
            summary=result["summary"],
            message=f"Loop {result['loop_id']} completed with status: {result['status']}"
        )

    except Exception as e:
        logger.error(f"Error en start_loop: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/observe", response_model=PhaseResponse)
async def observe(context: Optional[ContextRequest] = None):
    """Ejecuta solo la fase OBSERVE"""
    if loop_manager is None:
        raise HTTPException(status_code=500, detail="Loop manager not initialized")

    try:
        context_dict = context.dict() if context else {}
        result = loop_manager.run_phase("observe", context=context_dict)

        return PhaseResponse(
            phase="observe",
            timestamp=result["timestamp"],
            status="completed" if result.get("ready_for_orient") else "failed",
            summary=result.get("summary"),
            data=result
        )

    except Exception as e:
        logger.error(f"Error en observe: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/orient", response_model=PhaseResponse)
async def orient(context: Optional[ContextRequest] = None):
    """Ejecuta solo la fase ORIENT (requiere datos previos de OBSERVE)"""
    if loop_manager is None:
        raise HTTPException(status_code=500, detail="Loop manager not initialized")

    try:
        # Primero ejecutar OBSERVE
        context_dict = context.dict() if context else {}
        observe_result = loop_manager.run_phase("observe", context=context_dict)

        # Luego ORIENT
        result = loop_manager.run_phase("orient", input_data=observe_result, context=context_dict)

        return PhaseResponse(
            phase="orient",
            timestamp=result["timestamp"],
            status="completed" if result.get("ready_for_decide") else "failed",
            summary=result.get("summary"),
            data=result
        )

    except Exception as e:
        logger.error(f"Error en orient: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/decide", response_model=PhaseResponse)
async def decide(context: Optional[ContextRequest] = None):
    """Ejecuta fase DECIDE (requiere OBSERVE y ORIENT previos)"""
    if loop_manager is None:
        raise HTTPException(status_code=500, detail="Loop manager not initialized")

    try:
        context_dict = context.dict() if context else {}

        # Ejecutar fases previas
        observe_result = loop_manager.run_phase("observe", context=context_dict)
        orient_result = loop_manager.run_phase("orient", input_data=observe_result, context=context_dict)

        # Ejecutar DECIDE
        result = loop_manager.run_phase("decide", input_data=orient_result, context=context_dict)

        return PhaseResponse(
            phase="decide",
            timestamp=result["timestamp"],
            status="completed" if result.get("ready_for_act") else "failed",
            summary=result.get("summary"),
            data=result
        )

    except Exception as e:
        logger.error(f"Error en decide: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/act", response_model=PhaseResponse)
async def act(context: Optional[ContextRequest] = None):
    """Ejecuta fase ACT (requiere todas las fases previas)"""
    if loop_manager is None:
        raise HTTPException(status_code=500, detail="Loop manager not initialized")

    try:
        context_dict = context.dict() if context else {}

        # Ejecutar todas las fases previas
        observe_result = loop_manager.run_phase("observe", context=context_dict)
        orient_result = loop_manager.run_phase("orient", input_data=observe_result, context=context_dict)
        decide_result = loop_manager.run_phase("decide", input_data=orient_result, context=context_dict)

        # Ejecutar ACT
        result = loop_manager.run_phase("act", input_data=decide_result, context=context_dict)

        return PhaseResponse(
            phase="act",
            timestamp=result["timestamp"],
            status=result.get("summary", {}).get("overall_status", "unknown"),
            summary=result.get("summary"),
            data=result
        )

    except Exception as e:
        logger.error(f"Error en act: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/report", response_model=ReportResponse)
async def get_report(loop_id: Optional[str] = None, format: str = "json"):
    """Obtiene reporte de un ciclo OODA"""
    if loop_manager is None:
        raise HTTPException(status_code=500, detail="Loop manager not initialized")

    try:
        if loop_id:
            # Buscar loop específico
            loop_history = loop_manager.get_loop_history(limit=100)
            loop_result = next((l for l in loop_history if l.get("loop_id") == loop_id), None)

            if not loop_result:
                raise HTTPException(status_code=404, detail=f"Loop {loop_id} not found")
        else:
            # Usar último loop
            loop_result = loop_manager.get_current_loop()

            if not loop_result:
                raise HTTPException(status_code=404, detail="No loops available")

        return ReportResponse(
            report_type=format,
            loop_id=loop_result.get("loop_id"),
            generated_at=loop_result.get("end_time", ""),
            data=loop_result
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error en get_report: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/history")
async def get_history(limit: int = 10):
    """Obtiene historial de ciclos OODA"""
    if loop_manager is None:
        raise HTTPException(status_code=500, detail="Loop manager not initialized")

    try:
        history = loop_manager.get_loop_history(limit=limit)
        return {
            "total": len(history),
            "loops": history
        }

    except Exception as e:
        logger.error(f"Error en get_history: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/statistics")
async def get_statistics():
    """Obtiene estadísticas de todos los ciclos OODA"""
    if loop_manager is None:
        raise HTTPException(status_code=500, detail="Loop manager not initialized")

    try:
        stats = loop_manager.get_loop_statistics()
        return stats

    except Exception as e:
        logger.error(f"Error en get_statistics: {e}")
        raise HTTPException(status_code=500, detail=str(e))
