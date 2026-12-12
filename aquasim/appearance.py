"""Appearance — компонент рыбы (композиция)."""
from __future__ import annotations


class Appearance:
    def __init__(self, color: str, size: float) -> None:
        self._color = color
        self._size = max(0.0, size)
        self._brightness = 1.0  # насыщенность окраски

    @property
    def color(self) -> str:
        return self._color if self._brightness >= 0.5 else f"pale {self._color}"

    @property
    def size(self) -> float:
        return self._size

    @property
    def brightness(self) -> float:
        return self._brightness

    def grow(self, delta: float) -> None:
        self._size = max(0.0, self._size + delta)

    def fade(self) -> None:
        """Окраска тускнеет при голодании/стрессе."""
        self._brightness = max(0.2, self._brightness - 0.05)
