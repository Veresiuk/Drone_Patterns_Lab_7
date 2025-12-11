from dataclasses import dataclass
from typing import Dict, Any

@dataclass
class EnvironmentEvent:
    """Базовий об'єкт події, що публікується середовищем."""
    event_type: str
    reading: Dict[str, Any]
    timestamp: float