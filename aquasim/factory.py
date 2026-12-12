"""SpeciesFactory — фабрика создания обитателей."""
from __future__ import annotations

from .entities import Algae, Angelfish, Anubias, AquaticEntity, Cichlid, Guppy, Snail


class SpeciesFactory:
    _REGISTRY: dict[str, type[AquaticEntity]] = {
        "guppy": Guppy,
        "cichlid": Cichlid,
        "angelfish": Angelfish,
        "algae": Algae,
        "anubias": Anubias,
        "snail": Snail,
    }

    @staticmethod
    def create_entity(species: str, name: str) -> AquaticEntity:
        key = species.strip().lower()
        if key not in SpeciesFactory._REGISTRY:
            available = ", ".join(SpeciesFactory.get_available_species())
            raise ValueError(f"Неизвестный вид {species!r}. Доступны: {available}")
        return SpeciesFactory._REGISTRY[key](name)

    @staticmethod
    def get_available_species() -> list[str]:
        return sorted(SpeciesFactory._REGISTRY)
