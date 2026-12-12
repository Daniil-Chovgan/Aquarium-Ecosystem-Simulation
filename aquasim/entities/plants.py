"""Plant и конкретные виды растений."""
from __future__ import annotations

from typing import TYPE_CHECKING

from .base import AquaticEntity

if TYPE_CHECKING:
    from ..water import WaterParameters


class Plant(AquaticEntity):
    PHOTOSYNTHESIS_RATE = 0.3

    def __init__(self, name: str, biomass: float = 5.0) -> None:
        super().__init__(name)
        self._biomass = max(0.0, biomass)

    @property
    def biomass(self) -> float:
        return self._biomass

    def photosynthesize(self, light: float) -> float:
        gain = max(0.0, light) * self.PHOTOSYNTHESIS_RATE
        self._biomass += gain
        return gain

    def grow(self, env: WaterParameters) -> None:
        if not self._is_alive:
            return
        if env.light_level > 0.1:
            gain = self.photosynthesize(env.light_level)
            env.oxygenate(gain * 0.4)     # растения выделяют кислород
            env.pollute(-gain * 0.1)      # и поглощают аммиак
            self.heal(0.5)
        else:
            env.consume_oxygen(0.05)      # ночью — дыхание
        if self._biomass <= 0.05:
            self.apply_damage(5.0)

    def nibble(self, amount: float) -> float:
        """Сколько биомассы съел травоядный (используется стратегиями)."""
        eaten = min(max(0.0, amount), self._biomass)
        self._biomass -= eaten
        self.apply_damage(eaten * 0.5)
        return eaten

    def live_tick(self, env: WaterParameters) -> None:
        super().live_tick(env)
        if self._is_alive:
            self.grow(env)

    def get_species(self) -> str:
        return "Plant"


class Algae(Plant):
    PHOTOSYNTHESIS_RATE = 0.9  # растёт быстро

    def __init__(self, name: str) -> None:
        super().__init__(name, biomass=2.0)

    def get_species(self) -> str:
        return "Algae"


class Anubias(Plant):
    PHOTOSYNTHESIS_RATE = 0.12  # растёт медленно, но живуч

    def __init__(self, name: str) -> None:
        super().__init__(name, biomass=8.0)

    def get_species(self) -> str:
        return "Anubias"
