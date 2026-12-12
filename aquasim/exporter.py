"""SimulationExporter — выгрузка истории в CSV/JSON."""
from __future__ import annotations

import csv
import json
from pathlib import Path


class SimulationExporter:
    @staticmethod
    def to_csv(history: list[dict], filepath: str) -> None:
        path = Path(filepath)
        path.parent.mkdir(parents=True, exist_ok=True)
        if not history:
            path.write_text("", encoding="utf-8")
            return

        fieldnames: list[str] = []
        for record in history:
            for key in record:
                if key not in fieldnames:
                    fieldnames.append(key)

        with path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames, restval="")
            writer.writeheader()
            writer.writerows(history)

    @staticmethod
    def to_json(history: list[dict], filepath: str) -> None:
        path = Path(filepath)
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8") as f:
            json.dump(history, f, ensure_ascii=False, indent=2, default=str)
