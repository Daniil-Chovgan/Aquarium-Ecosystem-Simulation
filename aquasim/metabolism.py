"""Metabolism — компонент рыбы (композиция)."""
from __future__ import annotations


class Metabolism:
    MAX_ENERGY = 100.0
    MAX_HUNGER = 100.0
    STARVATION_HUNGER = 80.0

    def __init__(self, energy: float = 60.0, hunger: float = 20.0) -> None:
        self._energy = max(0.0, min(self.MAX_ENERGY, energy))
        self._hunger = max(0.0, min(self.MAX_HUNGER, hunger))

    @property
    def energy(self) -> float:
        return self._energy

    @property
    def hunger(self) -> float:
        return self._hunger

    def consume(self, nutrition: float) -> None:
        if nutrition <= 0:
            return
        self._energy = min(self.MAX_ENERGY, self._energy + nutrition)
        self._hunger = max(0.0, self._hunger - nutrition * 1.5)

    def spend(self, amount: float) -> None:
        if amount <= 0:
            return
        self._energy = max(0.0, self._energy - amount)
        self._hunger = min(self.MAX_HUNGER, self._hunger + amount * 1.2)

    def is_starving(self) -> bool:
        return self._energy <= 0.0 or self._hunger >= self.STARVATION_HUNGER
