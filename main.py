import json
import uvicorn
import os
import sys

# Додати кореневий каталог проєкту до шляху
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Приклад конфігурації місії
SAMPLE_CONFIG = {
    "mission_id": "SEA-001",
    "mission_type": "SeaExploration",
    "environment_type": "Air",
    "platform_type": "AirPlatform",
    "target_area": {"lat": 40.71, "lon": -74.00},
    "base_area": {"lat": 40.0, "lon": -74.5},
    "thresholds": {"wind_speed": 5.0}, # Низький поріг для спрацьовування CoR
    "behavior_params": {}
}

def run_demo():
    """Симуляція запуску місії через фабрику (без використання API)."""
    from drones.factory.mission_factory import MissionFactory
    
    print("--- Запуск Demo Місії через Factory (Template, Bridge, Strategy, CoR) ---")
    
    try:
        # 1. Factory створює та компонує всі патерни
        mission = MissionFactory.create_from_dict(SAMPLE_CONFIG)
        
        # 2. Виконання місії (Template Method)
        mission_results = mission.execute_mission()
        
        print("\n--- Результати місії ---")
        print(json.dumps(mission_results, indent=4))
        
    except Exception as e:
        print(f"\n[DEMO ERROR] Критична помилка під час демонстрації: {e}")

def run_api_server():
    """Запуск FastAPI сервера."""
    from drones.api.server import app
    print("\n--- Запуск API сервера (http://127.0.0.1:8000/docs) ---")
    uvicorn.run(app, host="127.0.0.1", port=8000)

if __name__ == "__main__":
    run_demo()
    # Якщо ви хочете запустити API, розкоментуйте рядок нижче та встановіть `uvicorn`
    # run_api_server()