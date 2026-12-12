"""WaterParameters — композиция внутри Aquarium."""
from __future__ import annotations

from .enums import LightPhase


class WaterParameters:
    """Физико-химические показатели воды."""

    TEMP_MIN, TEMP_MAX = 10.0, 40.0
    PH_MIN, PH_MAX = 4.0, 10.0
    OXYGEN_MAX = 12.0
    AMMONIA_MAX = 5.0

    def __init__(
        self,
        temperature: float = 25.0,
        ph: float = 7.0,
        oxygen: float = 8.0,
        ammonia: float = 0.02,
        light_level: float = 1.0,
        phase: LightPhase = LightPhase.DAY,
    ) -> None:
        self._temperature = self._clamp(temperature, self.TEMP_MIN, self.TEMP_MAX)
        self._ph = self._clamp(ph, self.PH_MIN, self.PH_MAX)
        self._oxygen = self._clamp(oxygen, 0.0, self.OXYGEN_MAX)
        self._ammonia = self._clamp(ammonia, 0.0, self.AMMONIA_MAX)
        self._light_level = self._clamp(light_level, 0.0, 1.0)
        self._phase = phase

    # ---------- свойства ----------
    @property
    def temperature(self) -> float:
        return self._temperature

    @temperature.setter
    def temperature(self, value: float) -> None:
        self._temperature = self._clamp(value, self.TEMP_MIN, self.TEMP_MAX)

    @property
    def ph(self) -> float:
        return self._ph

    @ph.setter
    def ph(self, value: float) -> None:
        self._ph = self._clamp(value, self.PH_MIN, self.PH_MAX)

    @property
    def oxygen(self) -> float:
        return self._oxygen

    @oxygen.setter
    def oxygen(self, value: float) -> None:
        self._oxygen = self._clamp(value, 0.0, self.OXYGEN_MAX)

    @property
    def ammonia(self) -> float:
        return self._ammonia

    @ammonia.setter
    def ammonia(self, value: float) -> None:
        self._ammonia = self._clamp(value, 0.0, self.AMMONIA_MAX)

    @property
    def light_level(self) -> float:
        return self._light_level

    @light_level.setter
    def light_level(self, value: float) -> None:
        self._light_level = self._clamp(value, 0.0, 1.0)

    @property
    def phase(self) -> LightPhase:
        return self._phase

    @phase.setter
    def phase(self, value: LightPhase) -> None:
        self._phase = value

    # ---------- поведение ----------
    def is_comfortable(
        self, temp_range: tuple[float, float], ph_range: tuple[float, float]
    ) -> bool:
        t_lo, t_hi = temp_range
        p_lo, p_hi = ph_range
        return t_lo <= self._temperature <= t_hi and p_lo <= self._ph <= p_hi

    def pollute(self, amount: float) -> None:
        """Отрицательное amount — поглощение аммиака (например, растениями)."""
        self.ammonia = self._ammonia + amount

    def consume_oxygen(self, amount: float) -> None:
        self.oxygen = self._oxygen - amount

    def oxygenate(self, amount: float) -> None:
        self.oxygen = self._oxygen + amount

    def adjust_temperature(self, delta: float) -> None:
        self.temperature = self._temperature + delta

    def adjust_ph(self, delta: float) -> None:
        self.ph = self._ph + delta

    @staticmethod
    def _clamp(value: float, lo: float, hi: float) -> float:
        return max(lo, min(hi, value))

    def __repr__(self) -> str:
        return (
            f"WaterParameters(T={self._temperature:.1f}, pH={self._ph:.2f}, "
            f"O2={self._oxygen:.2f}, NH3={self._ammonia:.3f}, "
            f"light={self._light_level:.2f}, phase={self._phase.value})"
        )
