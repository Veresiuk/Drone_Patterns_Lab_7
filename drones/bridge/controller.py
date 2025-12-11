from drones.bridge.base import MovementImplementor
from drones.config.mission_config import Coord

class DroneController:
    """Абстракція Контролера Дрона (Abstraction)."""

    def __init__(self, implementor: MovementImplementor):
        # Композиція: Контролер містить Реалізатора
        self._implementor = implementor 

    def goto(self, coord: Coord, retries: int = 3):
        """Високорівнева команда руху."""
        self._implementor.move_to(coord)

    def takeoff(self):
        self._implementor.takeoff()

    def land(self):
        self._implementor.land()

    def adjust_course(self, vector: tuple):
        self._implementor.adjust_course(vector)

    def set_swarm(self):
        self._implementor.set_mode('swarm')