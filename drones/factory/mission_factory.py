from drones.config.mission_config import MissionConfig, Coord
from drones.template.base import DroneMission
from drones.bridge.controller import DroneController
from drones.bridge.air import AirPlatform
from drones.environment.air_env import AirEnvironment
from drones.strategy.wind_reaction import WindReaction
from drones.cor.reroute_handler import ReRouteHandler
from drones.cor.emergency_land_handler import EmergencyLandHandler
from drones.missions.sea_exploration import SeaExploration
from drones.observer.event_bus import EventBus

# Реєстрація доступних класів
PLATFORM_MAP = {'AirPlatform': AirPlatform}
MISSION_MAP = {'SeaExploration': SeaExploration}
ENVIRONMENT_MAP = {'AirEnvironment': AirEnvironment}
STRATEGY_MAP = {'WindReaction': WindReaction}

class MissionFactory:
    """Фабрика для створення повної системи місії [cite: 115-121]."""

    @staticmethod
    def create_from_dict(cfg_dict: dict) -> DroneMission:
        """Створює повну місію з конфігурації."""
        
        # 1. Створення MissionConfig
        cfg = MissionConfig(
            mission_id=cfg_dict['mission_id'],
            mission_type=cfg_dict['mission_type'],
            environment_type=cfg_dict['environment_type'],
            platform_type=cfg_dict['platform_type'],
            mode=cfg_dict.get('mode', 'single'),
            target_area=Coord(**cfg_dict['target_area']),
            base_area=Coord(**cfg_dict['base_area']),
            thresholds=cfg_dict.get('thresholds', {}),
            behavior_params=cfg_dict.get('behavior_params', {})
        )

        # 2. Створення MovementImplementor (Bridge Implementor)
        ImplementorClass = PLATFORM_MAP.get(cfg.platform_type) 
        if not ImplementorClass: raise ValueError("Невідомий platform_type")
        implementor = ImplementorClass()

        # 3. Створення DroneController (Bridge Abstraction)
        controller = DroneController(implementor)

        # 4. Створення Environment
        EnvClass = ENVIRONMENT_MAP.get(cfg.environment_type + 'Environment')
        if not EnvClass: raise ValueError("Невідомий environment_type")
        environment = EnvClass(EventBus)

        # 5. Створення ReactionStrategy
        wind_threshold = cfg.thresholds.get('wind_speed', 10.0)
        strategy = WindReaction(wind_threshold=wind_threshold)

        # 6. Створення Chain of Responsibility
        # Ланцюжок: ReRoute -> EmergencyLand
        failsafe_chain = ReRouteHandler(controller)
        emergency_handler = EmergencyLandHandler(controller)
        failsafe_chain.set_next(emergency_handler)

        # 7. Створення конкретної Mission (Template Method)
        MissionClass = MISSION_MAP.get(cfg.mission_type)
        if not MissionClass: raise ValueError("Невідомий mission_type")
        
        mission = MissionClass(
            config=cfg,
            controller=controller,
            environment=environment,
            strategy=strategy,
            failsafe_chain=failsafe_chain
        )
        
        return mission