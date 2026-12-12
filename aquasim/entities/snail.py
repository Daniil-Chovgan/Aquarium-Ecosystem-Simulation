"""Snail — санитар аквариума."""
from __future__ import annotations

from typing import TYPE_CHECKING

from ..strategies import DetritivoreStrategy, DietStrategy
from .base import AquaticEntity

if TYPE_CHECKING:
    from ..aquarium import Aquarium
    from ..water import WaterParameters


class Snail(AquaticEntity):
    def __init__(self, name: str, diet: DietStrategy | None = None) -> None:
        super().__init__(name)
        self._diet = diet if diet is not None else DetritivoreStrategy()  # агрегация

    @property
    def diet(self) -> DietStrategy:
        return self._diet

    def set_diet(self, strategy: DietStrategy) -> None:
        self._diet = strategy

    def clean(self, aquarium: Aquarium) -> float:
        if not self._is_alive:
            return 0.0
        eaten = self._diet.find_food(aquarium)
        self.heal(eaten * 0.5)
        return eaten

    def live_tick(self, env: WaterParameters) -> None:
        super().live_tick(env)
        if not self._is_alive:
            return
        # Улитки терпимы к аммиаку, но чувствительны к нехватке кислорода
        if env.oxygen < 2.0:
            self.apply_damage(1.5)
        else:
            self.heal(0.3)

    def get_species(self) -> str:
        return "Snail"
