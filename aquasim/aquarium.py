"""Aquarium — контейнер обитателей и оркестратор одного шага симуляции."""
from __future__ import annotations

from .entities import AquaticEntity, Fish, Plant, Snail
from .events import AquariumEvent, NoEvent, OverfeedingEvent
from .water import WaterParameters


class Aquarium:
    DETRITUS_PER_FISH = 0.15
    CORPSE_DETRITUS = 3.0

    def __init__(self, name: str, volume: float = 100.0) -> None:
        self._name = name
        self._volume = max(1.0, volume)
        self._water = WaterParameters()          # композиция
        self._entities: list[AquaticEntity] = []  # агрегация
        self._local_events: list[AquariumEvent] = [OverfeedingEvent()]
        self._last_event: AquariumEvent = NoEvent()
        self._food = 0.0
        self._detritus = 0.0

    # ---------- свойства ----------
    @property
    def name(self) -> str:
        return self._name

    @property
    def volume(self) -> float:
        return self._volume

    @property
    def water(self) -> WaterParameters:
        return self._water

    @property
    def food(self) -> float:
        return self._food

    @property
    def detritus(self) -> float:
        return self._detritus

    @property
    def entities(self) -> list[AquaticEntity]:
        return list(self._entities)

    @property
    def fishes(self) -> list[Fish]:
        return [e for e in self._entities if isinstance(e, Fish) and e.is_alive]

    @property
    def plants(self) -> list[Plant]:
        return [e for e in self._entities if isinstance(e, Plant) and e.is_alive]

    @property
    def snails(self) -> list[Snail]:
        return [e for e in self._entities if isinstance(e, Snail) and e.is_alive]

    @property
    def overfeeding_threshold(self) -> float:
        return self._volume * 0.1

    @property
    def last_event(self) -> AquariumEvent:
        return self._last_event

    # ---------- управление ----------
    def add_entity(self, entity: AquaticEntity) -> None:
        self._entities.append(entity)

    def add_food(self, amount: float) -> None:
        if amount > 0:
            self._food += amount

    def add_detritus(self, amount: float) -> None:
        if amount > 0:
            self._detritus += amount

    def take_food(self, amount: float) -> float:
        taken = min(max(0.0, amount), self._food)
        self._food -= taken
        return taken

    def take_detritus(self, amount: float) -> float:
        taken = min(max(0.0, amount), self._detritus)
        self._detritus -= taken
        return taken

    def remove_dead(self) -> int:
        dead = [e for e in self._entities if not e.is_alive]
        if dead:
            self._entities = [e for e in self._entities if e.is_alive]
            self._detritus += len(dead) * self.CORPSE_DETRITUS  # трупы -> органика
        return len(dead)

    # ---------- симуляция ----------
    def step(self) -> dict:
        # Локальные события сами проверяют условие и применяют себя
        event: AquariumEvent = NoEvent()
        for candidate in self._local_events:
            if candidate.try_trigger(self) and candidate.priority >= event.priority:
                event = candidate
        self._last_event = event

        # Жизнь обитателей
        for entity in list(self._entities):
            if not entity.is_alive:
                continue
            entity.live_tick(self._water)
            if not entity.is_alive:
                continue
            if isinstance(entity, Fish):
                entity.feed(self)
                entity.grow(self._water)
                self.add_detritus(self.DETRITUS_PER_FISH)
            elif isinstance(entity, Snail):
                entity.clean(self)
                self.add_detritus(self.DETRITUS_PER_FISH * 0.5)
            # Plant.grow вызывается внутри Plant.live_tick

        # Минерализация детрита
        decay = self._detritus * 0.05
        self._detritus -= decay
        self._water.pollute(decay * 0.15)
        self._water.consume_oxygen(decay * 0.1)

        self.remove_dead()

        stats = self.get_statistics()
        stats["event"] = event.code
        return stats

    def get_statistics(self) -> dict:
        alive = [e for e in self._entities if e.is_alive]
        avg_health = sum(e.health for e in alive) / len(alive) if alive else 0.0
        return {
            "entities": len(self._entities),
            "fish": len(self.fishes),
            "plants": len(self.plants),
            "snails": len(self.snails),
            "avg_health": round(avg_health, 2),
            "food": round(self._food, 2),
            "detritus": round(self._detritus, 2),
            "temperature": round(self._water.temperature, 2),
            "ph": round(self._water.ph, 2),
            "oxygen": round(self._water.oxygen, 2),
            "ammonia": round(self._water.ammonia, 3),
            "light_level": round(self._water.light_level, 2),
            "phase": self._water.phase.value,
        }

    def __repr__(self) -> str:
        return f"Aquarium({self._name!r}, volume={self._volume}, entities={len(self._entities)})"
