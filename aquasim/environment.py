"""EnvironmentController — суточный цикл и случайные события."""
from __future__ import annotations

import math
import random
from typing import TYPE_CHECKING

from .enums import AquariumEvent, LightPhase

if TYPE_CHECKING:
    from .water import WaterParameters


class EnvironmentController:
    BASE_TEMPERATURE = 25.0
    BASE_PH = 7.0
    BASE_OXYGEN = 8.0
    DAY_FRACTION = 0.6  # 60% суток — день

    def __init__(self, ticks_per_day: int = 24, seed: int | None = None) -> None:
        self._ticks_per_day = max(1, int(ticks_per_day))
        self._rng = random.Random(seed)

    @property
    def ticks_per_day(self) -> int:
        return self._ticks_per_day

    def update_environment(self, env: WaterParameters, tick: int) -> AquariumEvent:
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

        # 3. Случайные события
        roll = self._rng.random()
        if roll < 0.03:
            env.adjust_temperature(self._rng.uniform(3.0, 6.0))
            return AquariumEvent.HEATER_SPIKE
        if roll < 0.07:
            env.consume_oxygen(self._rng.uniform(1.5, 3.0))
            env.pollute(self._rng.uniform(0.3, 0.7))
            return AquariumEvent.FILTER_FAILURE
        if env.ammonia > 0.4 and env.light_level > 0.6 and roll < 0.2:
            env.consume_oxygen(1.5)
            env.adjust_ph(0.15)
            return AquariumEvent.ALGAE_BLOOM
        return AquariumEvent.NONE
