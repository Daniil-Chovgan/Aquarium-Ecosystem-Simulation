"""События аквариума — полиморфная иерархия классов.

Каждое событие само знает:
- как проверить условие своего возникновения;
- как применить своё воздействие к аквариуму;
- насколько оно приоритетно по сравнению с другими событиями.

Благодаря этому движок и аквариум не проверяют вид события через
перечисления и не содержат ветвлений под каждое конкретное событие.
"""
from __future__ import annotations

import random
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .aquarium import Aquarium


class AquariumEvent(ABC):
    """Абстрактное событие аквариума."""

    code: str = "event"
    priority: int = 0

    @abstractmethod
    def apply(self, aquarium: Aquarium) -> None:
        """Применить последствия события к аквариуму."""
        raise NotImplementedError

    def is_triggered(self, aquarium: Aquarium) -> bool:
        """Условие срабатывания для локальных (детерминированных) событий."""
        return False

    def try_trigger(self, aquarium: Aquarium) -> bool:
        """Проверить условие и, если оно выполнено, применить событие."""
        if not self.is_triggered(aquarium):
            return False
        self.apply(aquarium)
        return True

    def __str__(self) -> str:
        return self.code

    def __repr__(self) -> str:
        return f"<{type(self).__name__} code={self.code!r}>"


class NoEvent(AquariumEvent):
    """Отсутствие события."""

    code = "none"
    priority = 0

    def apply(self, aquarium: Aquarium) -> None:
        pass


class OverfeedingEvent(AquariumEvent):
    """Перекорм: излишек корма гниёт, загрязняет воду и выедает кислород."""

    code = "overfeeding"
    priority = 2
    ROTTEN_FRACTION = 0.3

    def is_triggered(self, aquarium: Aquarium) -> bool:
        return aquarium.food > aquarium.overfeeding_threshold

    def apply(self, aquarium: Aquarium) -> None:
        excess = aquarium.food - aquarium.overfeeding_threshold
        rotten = excess * self.ROTTEN_FRACTION
        aquarium.take_food(rotten)
        aquarium.add_detritus(rotten)
        aquarium.water.pollute(rotten * 0.1)
        aquarium.water.consume_oxygen(rotten * 0.2)


class RandomEnvironmentEvent(AquariumEvent):
    """Случайное фоновое событие среды.

    Вероятность задаётся в долях единицы; контроллер среды разыгрывает
    события последовательно, накапливая вероятности, — так же, как
    раньше проверялись пороги случайного числа.
    """

    priority = 1
    probability: float = 0.0

    @property
    def chance(self) -> float:
        return self.probability

    def is_possible(self, aquarium: Aquarium) -> bool:
        """Дополнительное условие, при котором событие вообще может случиться."""
        return True

    def apply(self, aquarium: Aquarium) -> None:
        raise NotImplementedError


class HeaterSpikeEvent(RandomEnvironmentEvent):
    """Скачок нагревателя."""

    code = "heater_spike"
    probability = 0.03

    def __init__(self, rng: random.Random) -> None:
        self._rng = rng

    def apply(self, aquarium: Aquarium) -> None:
        aquarium.water.adjust_temperature(self._rng.uniform(3.0, 6.0))


class FilterFailureEvent(RandomEnvironmentEvent):
    """Поломка фильтра: падает кислород, растёт аммиак."""

    code = "filter_failure"
    probability = 0.04

    def __init__(self, rng: random.Random) -> None:
        self._rng = rng

    def apply(self, aquarium: Aquarium) -> None:
        water = aquarium.water
        water.consume_oxygen(self._rng.uniform(1.5, 3.0))
        water.pollute(self._rng.uniform(0.3, 0.7))


class AlgaeBloomEvent(RandomEnvironmentEvent):
    """Цветение водорослей при высокой аммиачной нагрузке на свету."""

    code = "algae_bloom"
    probability = 0.13

    def is_possible(self, aquarium: Aquarium) -> bool:
        water = aquarium.water
        return water.ammonia > 0.4 and water.light_level > 0.6

    def apply(self, aquarium: Aquarium) -> None:
        water = aquarium.water
        water.consume_oxygen(1.5)
        water.adjust_ph(0.15)
