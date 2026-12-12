"""SimulationEngine — связывает аквариум, контроллер среды и логгер."""
from __future__ import annotations

from typing import TYPE_CHECKING

from .enums import AquariumEvent
from .environment import EnvironmentController
from .logger import SimulationLogger

if TYPE_CHECKING:
    from .aquarium import Aquarium


class SimulationEngine:
    def __init__(
        self,
        aquarium: Aquarium,
        controller: EnvironmentController | None = None,
        logger: SimulationLogger | None = None,
    ) -> None:
        self._aquarium = aquarium
        self._controller = controller if controller is not None else EnvironmentController()
        self._logger = logger if logger is not None else SimulationLogger()
        self._current_tick = 0

    @property
    def current_tick(self) -> int:
        return self._current_tick

    def run_tick(self) -> dict:
        env_event = self._controller.update_environment(
            self._aquarium.water, self._current_tick
        )
        stats = self._aquarium.step()

        # Локальное событие аквариума (перекорм) приоритетнее фонового
        local_event = AquariumEvent(stats["event"])
        event = local_event if local_event is not AquariumEvent.NONE else env_event

        record = {"tick": self._current_tick, **stats}
        record["event"] = event.value
        record["env_event"] = env_event.value

        self._logger.log(
            f"тик {record['tick']:>3} | {record['phase']:<5} | {event.value:<14} | "
            f"обитателей: {record['entities']} | здоровье: {record['avg_health']:>6} | "
            f"T={record['temperature']}C pH={record['ph']} "
            f"O2={record['oxygen']} NH3={record['ammonia']}"
        )
        self._current_tick += 1
        return record

    def run(self, ticks: int) -> list[dict]:
        return [self.run_tick() for _ in range(max(0, ticks))]
