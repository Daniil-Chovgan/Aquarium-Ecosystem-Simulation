"""SimulationLogger — простой консольный логгер."""
from __future__ import annotations


class SimulationLogger:
    def __init__(self, verbose: bool = True) -> None:
        self._verbose = verbose

    @property
    def verbose(self) -> bool:
        return self._verbose

    @verbose.setter
    def verbose(self, value: bool) -> None:
        self._verbose = value

    def log(self, message: str) -> None:
        if self._verbose:
            print(f"[SIM] {message}")
