from dataclasses import dataclass, field
from typing import Dict, Any

@dataclass
class Coord:
    lat: float
    lon: float

@dataclass
class MissionConfig:
    """Конфігурація для створення місії."""
    mission_id: str
    mission_type: str
    environment_type: str
    platform_type: str
    mode: str = 'single'
    target_area: Coord = field(default_factory=lambda: Coord(0.0, 0.0))
    base_area: Coord = field(default_factory=lambda: Coord(0.0, 0.0))
    thresholds: Dict[str, float] = field(default_factory=dict)
    behavior_params: Dict[str, Any] = field(default_factory=dict)