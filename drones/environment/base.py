from abc import ABC, abstractmethod
from typing import Dict, Any, Type
from drones.observer.event_bus import EventBus

class Environment(ABC):
    """Абстрактний базовий клас середовища[cite: 78]."""
    
    def __init__(self, event_bus: Type[EventBus]):
        self._event_bus = event_bus

    @abstractmethod
    def sample(self) -> Dict[str, Any]:
        """Отримати поточні показання середовища."""
        pass

    def start_monitoring(self):
        """Почати симуляцію моніторингу."""
        print(f"[Environment] {self.__class__.__name__}: Початок моніторингу.")
        # Симулюємо подію, яку має зловити Observer
        if self.__class__.__name__ == 'AirEnvironment':
            self.publish_event('HighWind', {'wind_speed': 15.5, 'visibility': 8.0})
        
    def publish_event(self, event_type: str, reading: Dict[str, Any]):
        from drones.observer.events import EnvironmentEvent
        event = EnvironmentEvent(
            event_type=event_type,
            reading=reading,
            timestamp=1.0 
        )
        self._event_bus.publish(event)