from drones.environment.base import Environment
from typing import Dict, Any

class AirEnvironment(Environment):
    """Конкретна реалізація повітряного середовища[cite: 21]."""
    
    def sample(self) -> Dict[str, Any]:
        """Приклад: повертає показання повітря[cite: 84]."""
        return {'wind_speed': 10.0, 'visibility': 10.0, 'temperature': 25.0}