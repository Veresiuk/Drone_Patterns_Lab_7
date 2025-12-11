from abc import ABC, abstractmethod
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from drones.template.base import DroneMission

class ReactionStrategy(ABC):
    """Інтерфейс для стратегій реакції на навколишнє середовище."""
    
    @abstractmethod
    def react(self, mission: 'DroneMission', reading: dict):
        """Виконати реакцію на показники середовища."""
        pass