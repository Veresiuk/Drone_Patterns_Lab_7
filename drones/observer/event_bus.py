from typing import Callable, Dict, List
from drones.observer.events import EnvironmentEvent

class EventBus:
    """Глобальна шина подій (Subject у Observer)."""
    _subscribers: Dict[str, List[Callable[[EnvironmentEvent], None]]] = {}

    @classmethod
    def subscribe(cls, event_type: str, callback: Callable[[EnvironmentEvent], None]):
        """Підписати обробник на тип події."""
        if event_type not in cls._subscribers:
            cls._subscribers[event_type] = []
        cls._subscribers[event_type].append(callback)

    @classmethod
    def publish(cls, event: EnvironmentEvent):
        """Опублікувати подію, викликаючи всі підписки."""
        print(f"[Observer] Опубліковано подію: {event.event_type}")
        if event.event_type in cls._subscribers:
            for callback in cls._subscribers[event.event_type]:
                callback(event)