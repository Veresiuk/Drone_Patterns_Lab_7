from abc import ABC, abstractmethod
from drones.config.mission_config import Coord

class MovementImplementor(ABC):
    """Інтерфейс Реалізатора руху (Implementor)."""

    @abstractmethod
    def takeoff(self): pass

    @abstractmethod
    def land(self): pass

    @abstractmethod
    def move_to(self, coord: Coord): pass

    @abstractmethod
    def adjust_course(self, vector: tuple): pass

    @abstractmethod
    def set_mode(self, mode: str): pass