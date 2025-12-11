from fastapi import APIRouter, HTTPException
from typing import Dict, Any
from drones.factory.mission_factory import MissionFactory
from drones.template.base import DroneMission

router = APIRouter()

# Зберігання активних місій (якщо б вони працювали асинхронно) та їхніх результатів
MISSION_STORAGE: Dict[str, Any] = {}

@router.post("/mission/run", response_model=Dict[str, str])
def run_mission(cfg: Dict[str, Any]):
    """Запуск нової місії[cite: 24, 124]."""
    try:
        mission: DroneMission = MissionFactory.create_from_dict(cfg)
        
        # Симуляція синхронного запуску для простоти API [cite: 248]
        results = mission.execute_mission()
        
        MISSION_STORAGE[mission.config.mission_id] = {
            "status": mission.mission_status,
            "results": results
        }
        
        return {"mission_id": mission.config.mission_id, "status": "Completed synchronously"}

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Mission failed: {e}")

@router.get("/mission/status/{id}", response_model=Dict[str, str])
def get_mission_status(id: str):
    """Отримати поточний статус місії[cite: 25, 125]."""
    if id not in MISSION_STORAGE:
        raise HTTPException(status_code=404, detail="Mission ID not found")
    
    return {"mission_id": id, "status": MISSION_STORAGE[id]['status']}

@router.get("/mission/result/{id}", response_model=Dict[str, Any])
def get_mission_result(id: str):
    """Отримати остаточні результати місії[cite: 26, 126]."""
    if id not in MISSION_STORAGE:
        raise HTTPException(status_code=404, detail="Mission ID not found")
    
    return MISSION_STORAGE[id]['results']