"""Демо-сценарий: 3 суток жизни аквариума (72 тика)."""
from aquasim import (Aquarium, EnvironmentController, Fish, HerbivoreStrategy,
                     SimulationEngine, SimulationExporter, SimulationLogger,
                     SpeciesFactory)


def build_aquarium() -> Aquarium:
    tank = Aquarium("Домашний аквариум", volume=120.0)

    population = [
        ("guppy", "Гуппи-1"), ("guppy", "Гуппи-2"), ("guppy", "Гуппи-3"),
        ("cichlid", "Цихлида-1"),
        ("angelfish", "Скалярия-1"),
        ("anubias", "Анубиас-1"), ("anubias", "Анубиас-2"),
        ("algae", "Водоросли-1"),
        ("snail", "Улитка-1"), ("snail", "Улитка-2"),
    ]
    for species, name in population:
        tank.add_entity(SpeciesFactory.create_entity(species, name))

    # Демонстрация паттерна Strategy: смена рациона "на лету"
    vegan = SpeciesFactory.create_entity("guppy", "Гуппи-веган")
    if isinstance(vegan, Fish):
        vegan.set_diet(HerbivoreStrategy())
    tank.add_entity(vegan)
    return tank


def main() -> None:
    print("Доступные виды:", ", ".join(SpeciesFactory.get_available_species()))

    tank = build_aquarium()
    engine = SimulationEngine(
        aquarium=tank,
        controller=EnvironmentController(ticks_per_day=24, seed=42),
        logger=SimulationLogger(verbose=True),
    )

    history: list[dict] = []
    for day in range(3):
        # Во второй день хозяин щедро перекормил рыб -> событие OVERFEEDING
        tank.add_food(25.0 if day == 1 else 10.0)
        history.extend(engine.run(24))

    SimulationExporter.to_csv(history, "output/history.csv")
    SimulationExporter.to_json(history, "output/history.json")

    print("\nИтоговая статистика:")
    for key, value in tank.get_statistics().items():
        print(f"  {key}: {value}")
    print(f"\nСохранено {len(history)} тиков: output/history.csv, output/history.json")


if __name__ == "__main__":
    main()
