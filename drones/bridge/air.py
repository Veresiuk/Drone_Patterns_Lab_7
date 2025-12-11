from drones.bridge.base import MovementImplementor
from drones.config.mission_config import Coord

class AirPlatform(MovementImplementor):
    """Конкретна реалізація для AirPlatform."""
    
    def takeoff(self):
        print("[Bridge:Air] Зліт: Двигуни запущені, набір висоти.")

    def land(self):
        print("[Bridge:Air] Посадка: Зниження та приземлення.")

    def move_to(self, coord: Coord):
        print(f"[Bridge:Air] Рух: Переміщення повітрям до ({coord.lat}, {coord.lon}).")

    def adjust_course(self, vector: tuple):
        print(f"[Bridge:Air] Корекція: Зміна курсу на {vector} для компенсації вітру.")

    def set_mode(self, mode: str):
        print(f"[Bridge:Air] Режим: Встановлено режим '{mode}'.")