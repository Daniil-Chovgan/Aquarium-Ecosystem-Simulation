"""Перечисления симуляции."""
from enum import Enum


class LightPhase(Enum):
    DAY = "day"
    NIGHT = "night"


class AquariumEvent(Enum):
    NONE = "none"
    OVERFEEDING = "overfeeding"
    FILTER_FAILURE = "filter_failure"
    ALGAE_BLOOM = "algae_bloom"
    HEATER_SPIKE = "heater_spike"
