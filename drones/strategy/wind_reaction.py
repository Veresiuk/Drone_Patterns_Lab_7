from drones.strategy.base import ReactionStrategy

class WindReaction(ReactionStrategy):
    """Стратегія реакції на сильний вітер."""
    
    def __init__(self, wind_threshold: float):
        self._threshold = wind_threshold
    
    def react(self, mission, reading: dict):
        wind_speed = reading.get('wind_speed', 0.0)
        
        if wind_speed > self._threshold:
            print(f"[Strategy:Wind] Критичний вітер ({wind_speed}). Передаю в CoR.")
            # Викликати ланцюжок CoR місії
            mission.handle_critical_issue({'type': 'HighWind', 'severity': 'DANGER', 'wind_speed': wind_speed})
        else:
            print(f"[Strategy:Wind] Вітер в межах норми ({wind_speed}).")