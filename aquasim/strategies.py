"""Паттерн Strategy: способы добычи пищи.

Импорт Aquarium — только под TYPE_CHECKING, чтобы разорвать
циклическую зависимость aquarium -> entities -> strategies.
"""
from __future__ import annotations

import random
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .aquarium import Aquarium


class DietStrategy(ABC):
    @abstractmethod
    def find_food(self, aquarium: Aquarium) -> float:
        """Вернуть количество усвоенной пищи за тик."""
        raise NotImplementedError


class PredatorStrategy(DietStrategy):
    """Охотится на мелкую рыбу; если жертв нет — ест белковый корм."""

    PREY_MAX_SIZE = 2.5   # хищники стартуют с размера 3.0 и жертвами быть не могут
    HUNT_CHANCE = 0.15
    HUNT_DAMAGE = 15.0
    FOOD_PORTION = 4.0

    def find_food(self, aquarium: Aquarium) -> float:
        prey = [f for f in aquarium.fishes if f.size <= self.PREY_MAX_SIZE]
        if prey and random.random() < self.HUNT_CHANCE:
            victim = min(prey, key=lambda f: f.health)  # самая ослабленная жертва
            victim.apply_damage(self.HUNT_DAMAGE)
            return 15.0 + victim.size * 3.0
        return aquarium.take_food(self.FOOD_PORTION)


class HerbivoreStrategy(DietStrategy):
    """Объедает растения; при их нехватке ест обычный корм."""

    PLANT_PORTION = 1.5
    FOOD_PORTION = 2.0

    def find_food(self, aquarium: Aquarium) -> float:
        for plant in aquarium.plants:
            if plant.biomass > 0.3:
                eaten = plant.nibble(self.PLANT_PORTION)
                if eaten > 0:
                    return eaten * 2.0
        return aquarium.take_food(self.FOOD_PORTION)


class OmnivoreStrategy(DietStrategy):
    """Всеядный: корм -> детрит -> немного растений."""

    def find_food(self, aquarium: Aquarium) -> float:
        nutrition = aquarium.take_food(2.0)
        if nutrition < 1.0:
            nutrition += aquarium.take_detritus(1.0) * 0.5
        if nutrition < 1.0:
            for plant in aquarium.plants:
                if plant.biomass > 1.0:
                    nutrition += plant.nibble(0.5)
                    break
        return nutrition


class DetritivoreStrategy(DietStrategy):
    """Детритофаг: очищает дно от органики."""

    def find_food(self, aquarium: Aquarium) -> float:
        eaten = aquarium.take_detritus(2.0)
        if eaten < 0.5:
            eaten += aquarium.take_food(1.0) * 0.5
        return eaten * 1.5
