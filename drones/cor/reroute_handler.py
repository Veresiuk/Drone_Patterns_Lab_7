from drones.cor.base import BaseHandler
from typing import Dict, Any, Optional

class ReRouteHandler(BaseHandler):
    """Обробник, що намагається перенаправити дрон."""
    
    def __init__(self, controller):
        self.controller = controller

    def handle(self, issue: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        if issue.get('severity') == 'DANGER':
            print("[CoR:ReRoute] Виявлено небезпеку. Пробую змінити маршрут.")
            # Симулюємо новий маршрут
            new_vector = (0.5, -0.2)
            self.controller.adjust_course(new_vector)
            return {"status": "Resolved", "action": "ReRoute", "vector": new_vector}
        
        return super().handle(issue)