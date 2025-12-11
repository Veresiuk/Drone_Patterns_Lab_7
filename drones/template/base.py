from abc import ABC, abstractmethod
from drones.bridge.controller import DroneController
from drones.config.mission_config import MissionConfig
from drones.environment.base import Environment
from drones.strategy.base import ReactionStrategy
from drones.cor.base import BaseHandler
from drones.observer.events import EnvironmentEvent
from drones.observer.event_bus import EventBus

class DroneMission(ABC):
    """Базовий клас місії, що реалізує Шаблонний Метод[cite: 44]."""

    def __init__(self, config: MissionConfig, controller: DroneController, 
                 environment: Environment, strategy: ReactionStrategy, 
                 failsafe_chain: BaseHandler):
        self.config = config
        self.controller = controller
        self.environment = environment
        self.strategy = strategy
        self.failsafe_chain = failsafe_chain
        self.mission_status = "READY"
        self.results = {}

    def execute_mission(self):
        """Шаблонний метод: фіксований алгоритм місії[cite: 8]."""
        try:
            self.mission_status = "RUNNING"
            print(f"\n--- Місія {self.config.mission_id}: розпочато ({self.config.mission_type}) ---")
            
            self.load_config()                 # [cite: 45]
            self.setup_event_subscriptions()   # [cite: 47]
            self.analyze_environment()         # [cite: 48]
            self.preflight_check()             # [cite: 49]
            self.controller.takeoff()          # Рух через Bridge
            
            self.navigate_to_area()            # [cite: 50]
            self.perform_payload_action()      # [cite: 51]
            self.check_and_react()             # Використання Strategy [cite: 52]
            
            self.collect_and_store_data()      # [cite: 53]
            self.return_to_base()              # [cite: 54]
            self.postprocess_results()         # [cite: 55]
            
            self.mission_status = "COMPLETED"
            print(f"--- Місія {self.config.mission_id}: успішно завершено ---\n")
        except Exception as e:
            self.mission_status = "FAILED"
            print(f"--- Місія {self.config.mission_id} не вдалася: {e} ---\n")
        
        return self.results

    # Абстрактні/Hook-методи для перевизначення підкласами
    @abstractmethod
    def perform_payload_action(self):
        """Основна дія місії."""
        pass
    
    def load_config(self):
        print(f"[Template] Крок: Завантаження конфігурації для {self.config.platform_type}.")
    
    def setup_event_subscriptions(self):
        """Підписка на події середовища (Observer)[cite: 12]."""
        EventBus.subscribe("HighWind", self.on_high_wind)
        print("[Template] Крок: Налаштовано підписку на HighWind.")
    
    def analyze_environment(self):
        print("[Template] Крок: Аналіз середовища перед місією.")
        self.environment.start_monitoring()

    def check_and_react(self):
        """Крок циклу реакції, що використовує Strategy[cite: 52]."""
        # Симуляція отримання показників, які призводять до реакції
        reading = self.environment.sample() 
        self.strategy.react(self, reading) # Делегування до Strategy

    def handle_critical_issue(self, issue: dict):
        """Виклик ланцюжка CoR при виникненні проблеми[cite: 13]."""
        print(f"[CoR] Виклик Fail-Safe Chain of Responsibility для {issue.get('type')}...")
        result = self.failsafe_chain.handle(issue)
        if result:
            print(f"[CoR] Проблема вирішена: {result}")
        else:
            raise Exception(f"Несправність не вирішена CoR: {issue.get('type')}")

    def on_high_wind(self, event: EnvironmentEvent):
        """Конкретний обробник події Observer."""
        print(f"[Observer] Місія реагує на HighWind: {event.reading['wind_speed']}")
        # Можна викликати стратегію або CoR безпосередньо
        self.strategy.react(self, event.reading)
        
    def navigate_to_area(self):
        print(f"[Template] Крок: Навігація до цільової зони {self.config.target_area}.")
        self.controller.goto(self.config.target_area)
        
    def collect_and_store_data(self):
        print("[Template] Крок: Збір та збереження даних.")
        self.results['data'] = f"{self.config.mission_type} data collected."
    
    def return_to_base(self):
        print(f"[Template] Крок: Повернення на базу {self.config.base_area}.")
        self.controller.goto(self.config.base_area)
    
    def preflight_check(self):
        print("[Template] Крок: Перевірка перед польотом: ОК.")

    def postprocess_results(self):
        print("[Template] Крок: Постобробка результатів.")
        self.results['status'] = 'Finalized'