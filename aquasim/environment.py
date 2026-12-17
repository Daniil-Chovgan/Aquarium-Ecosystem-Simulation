"""EnvironmentController — суточный цикл и случайные события среды."""
from __future__ import annotations

import math
import random
from typing import TYPE_CHECKING

from .enums import LightPhase
from .events import (AlgaeBloomEvent, AquariumEvent, FilterFailureEvent,
                     HeaterSpikeEvent, NoEvent, RandomEnvironmentEvent)

if TYPE_CHECKING:
    from .aquarium import Aquarium


class EnvironmentController:
    BASE_TEMPERATURE = 25.0
    BASE_PH = 7.0
    BASE_OXYGEN = 8.0
    DAY_FRACTION = 0.6  # 60% суток — день

    def __init__(self, ticks_per_day: int = 24, seed: int | None = None) -> None:
        self._ticks_per_day = max(1, int(ticks_per_day))
        self._rng = random.Random(seed)
        self._events: list[RandomEnvironmentEvent] = [
            HeaterSpikeEvent(self._rng),
            FilterFailureEvent(self._rng),
            AlgaeBloomEvent(),
        ]

    @property
    def ticks_per_day(self) -> int:
        return self._ticks_per_day

    def update_environment(self, aquarium: Aquarium, tick: int) -> AquariumEvent:
        env = aquarium.water

        # 1. Суточный цикл освещения
        day_tick = tick % self._ticks_per_day
        day_ticks = max(1, int(self._ticks_per_day * self.DAY_FRACTION))
        if day_tick < day_ticks:
            env.phase = LightPhase.DAY
            env.light_level = 0.4 + 0.6 * math.sin(math.pi * day_tick / day_ticks)
        else:
            env.phase = LightPhase.NIGHT
            env.light_level = 0.05

        # 2. Естественная стабилизация (термостат, аэрация, биофильтрация)
        env.temperature = env.temperature + (self.BASE_TEMPERATURE - env.temperature) * 0.2
        env.ph = env.ph + (self.BASE_PH - env.ph) * 0.1
        env.oxygen = env.oxygen + (self.BASE_OXYGEN - env.oxygen) * 0.25
        env.pollute(-env.ammonia * 0.15)

        # 3. Случайные события: контроллер лишь разыгрывает их и делегирует
        #    применение самому событию (полиморфизм)
        roll = self._rng.random()
        cumulative = 0.0
        for event in self._events:
            if not event.is_possible(aquarium):
                continue
            cumulative += event.chance
            if roll < cumulative:
                event.apply(aquarium)
                return event
        return NoEvent()
