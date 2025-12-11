from drones.template.base import DroneMission

class SeaExploration(DroneMission):
    """Конкретна місія для морської розвідки[cite: 19]."""
    
    def perform_payload_action(self):
        print("[Mission] Виконання: Морське сканування та збір гідрографічних даних.")
        # Тут може бути використання спеціальних команд контролера для занурення
        pass