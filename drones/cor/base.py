from abc import ABC, abstractmethod
from typing import Optional, Dict, Any

class BaseHandler(ABC):
    """Базовий клас для обробників у ланцюжку CoR."""
    
    _next_handler: Optional['BaseHandler'] = None

    def set_next(self, handler: 'BaseHandler') -> 'BaseHandler':
        """Встановлює наступний обробник і повертає його."""
        self._next_handler = handler
        return handler

    @abstractmethod
    def handle(self, issue: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Обробка проблеми або передача наступному обробнику."""
        if self._next_handler:
            return self._next_handler.handle(issue)
        return None  # Ланцюжок вичерпано