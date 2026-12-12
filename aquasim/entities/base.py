"""AquaticEntity — абстрактный базовый класс всех обитателей."""
from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ..water import WaterParameters


class AquaticEntity(ABC):
    MAX_HEALTH = 100.0

    def __init__(self, name: str, health: float = 100.0) -> None:
        self._name = name
        self._health = max(0.0, min(self.MAX_HEALTH, health))
        self._age = 0
        self._is_alive = self._health > 0

    @property
    def name(self) -> str:
        return self._name

    @property
    def health(self) -> float:
        return self._health

    @property
    def age(self) -> int:
        return self._age

    @property
    def is_alive(self) -> bool:
        return self._is_alive

    def live_tick(self, env: WaterParameters) -> None:
        """Базовый тик жизни: старение и проверка гибели.
        Наследники расширяют поведение и вызывают super().live_tick(env)."""
        if not self._is_alive:
            return
        self._age += 1
        if self._health <= 0:
            self._is_alive = False

    @abstractmethod
    def get_species(self) -> str:
        raise NotImplementedError

    # Вспомогательные методы для взаимодействия со стратегиями/средой
    def apply_damage(self, amount: float) -> None:
        if amount <= 0 or not self._is_alive:
            return
        self._health = max(0.0, self._health - amount)
        if self._health <= 0:
            self._is_alive = False

    def heal(self, amount: float) -> None:
        if amount <= 0 or not self._is_alive:
            return
        self._health = min(self.MAX_HEALTH, self._health + amount)

    def __repr__(self) -> str:
        return (
            f"<{self.get_species()} {self._name!r} hp={self._health:.1f} "
            f"age={self._age} alive={self._is_alive}>"
        )
