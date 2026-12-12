"""Fish и конкретные виды рыб."""
from __future__ import annotations

from typing import TYPE_CHECKING

from ..appearance import Appearance
from ..metabolism import Metabolism
from ..strategies import DietStrategy, OmnivoreStrategy, PredatorStrategy
from .base import AquaticEntity

if TYPE_CHECKING:
    from ..aquarium import Aquarium
    from ..water import WaterParameters


class Fish(AquaticEntity):
    TEMP_RANGE: tuple[float, float] = (22.0, 28.0)
    PH_RANGE: tuple[float, float] = (6.5, 7.8)
    BASE_COST = 1.0

    def __init__(
        self,
        name: str,
        color: str,
        size: float,
        max_size: float,
        diet: DietStrategy | None = None,
    ) -> None:
        super().__init__(name)
        self._metabolism = Metabolism()          # композиция
        self._appearance = Appearance(color, size)  # композиция
        self._max_size = max_size
        self._diet = diet                        # агрегация

    # ---------- свойства-делегаты ----------
    @property
    def size(self) -> float:
        return self._appearance.size

    @property
    def color(self) -> str:
        return self._appearance.color

    @property
    def max_size(self) -> float:
        return self._max_size

    @property
    def energy(self) -> float:
        return self._metabolism.energy

    @property
    def hunger(self) -> float:
        return self._metabolism.hunger

    @property
    def diet(self) -> DietStrategy | None:
        return self._diet

    # ---------- поведение ----------
    def set_diet(self, strategy: DietStrategy) -> None:
        self._diet = strategy

    def feed(self, aquarium: Aquarium) -> float:
        if self._diet is None or not self._is_alive:
            return 0.0
        nutrition = self._diet.find_food(aquarium)
        self._metabolism.consume(nutrition)
        return nutrition

    def grow(self, env: WaterParameters) -> None:
        if not self._is_alive:
            return
        comfortable = env.is_comfortable(self.TEMP_RANGE, self.PH_RANGE)
        if (
            comfortable
            and self._metabolism.energy > 40.0
            and self._appearance.size < self._max_size
        ):
            delta = min(
                0.06 * (1.0 + self._metabolism.energy / 100.0),
                self._max_size - self._appearance.size,
            )
            self._appearance.grow(delta)
            self._metabolism.spend(delta * 1.5)
        elif self._metabolism.is_starving():
            self._appearance.fade()

    def live_tick(self, env: WaterParameters) -> None:
        super().live_tick(env)
        if not self._is_alive:
            return
        self._metabolism.spend(self.BASE_COST + self._appearance.size * 0.1)

        comfortable = env.is_comfortable(self.TEMP_RANGE, self.PH_RANGE)
        if not comfortable:
            self.apply_damage(2.0)
        if env.ammonia > 0.5:
            self.apply_damage(3.0)
        if env.oxygen < 4.0:
            self.apply_damage(2.0)
        if self._metabolism.is_starving():
            self.apply_damage(4.0)
        elif comfortable:
            self.heal(0.5)

    def get_species(self) -> str:
        return "Fish"


class Guppy(Fish):
    def __init__(self, name: str) -> None:
        super().__init__(name, color="orange", size=1.0, max_size=2.5,
                         diet=OmnivoreStrategy())

    def get_species(self) -> str:
        return "Guppy"


class Cichlid(Fish):
    TEMP_RANGE = (24.0, 29.0)
    PH_RANGE = (7.0, 8.5)

    def __init__(self, name: str) -> None:
        super().__init__(name, color="blue", size=3.5, max_size=8.0,
                         diet=PredatorStrategy())

    def get_species(self) -> str:
        return "Cichlid"


class Angelfish(Fish):
    TEMP_RANGE = (24.0, 30.0)
    PH_RANGE = (6.5, 7.6)

    def __init__(self, name: str) -> None:
        super().__init__(name, color="silver", size=3.0, max_size=6.0,
                         diet=OmnivoreStrategy())

    def get_species(self) -> str:
        return "Angelfish"
