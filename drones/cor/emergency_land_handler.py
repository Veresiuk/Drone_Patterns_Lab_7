from drones.cor.base import BaseHandler
from typing import Dict, Any, Optional

class EmergencyLandHandler(BaseHandler):
    """Обробник аварійної посадки (останній у ланцюжку)."""
    
    def __init__(self, controller):
        self.controller = controller

    def handle(self, issue: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        if issue.get('severity') == 'CRITICAL' or not super().handle(issue):
            print("[CoR:Emergency] Проблема не вирішена або критична! Виконую аварійну посадку.")
            self.controller.land()
            return {"status": "Resolved", "action": "Emergency Land"}
        
        return None # Якщо не критично і є наступний (але це останній), повертаємо None