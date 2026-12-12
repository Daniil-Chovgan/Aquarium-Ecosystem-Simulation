# Aquarium Ecosystem Simulation

Проект по дисциплине «Объектно-ориентированное программирование».
Симуляция жизни обитателей аквариума (рыбы, растения, улитки) в зависимости от параметров воды
(температура, pH, кислород, аммиак), смены дня и ночи и аварийных событий
(перекорм, поломка фильтра, скачок нагревателя, цветение водорослей).

## Архитектура и паттерны
- **Наследование:** абстрактный базовый класс `AquaticEntity`, промежуточные классы `Fish`, `Plant`, `Snail` и конкретные виды (`Guppy`, `Cichlid`, `Angelfish`, `Algae`, `Anubias`).
- **Паттерн «Стратегия»:** абстрактный `DietStrategy` и реализации (`PredatorStrategy`, `HerbivoreStrategy`, `OmnivoreStrategy`, `DetritivoreStrategy`) с возможностью смены рациона во время выполнения (`set_diet`).
- **Паттерн «Фабрика»:** класс `SpeciesFactory` для создания обитателей по строковому идентификатору вида.
- **Композиция:** `Metabolism` и `Appearance` внутри `Fish`, `WaterParameters` внутри `Aquarium`.
- **Агрегация:** список `AquaticEntity` внутри `Aquarium`, объект `DietStrategy` внутри `Fish` и `Snail`.
- **Ассоциация:** взаимодействие `SimulationEngine` с `Aquarium`, `EnvironmentController` и `SimulationLogger`.

## Структура проекта
- `aquasim/enums.py` - перечисления `LightPhase` и `AquariumEvent`
- `aquasim/water.py` - модель параметров воды
- `aquasim/environment.py` - контроллер среды: суточный цикл и случайные события
- `aquasim/metabolism.py`, `aquasim/appearance.py` - компоненты рыбы (метаболизм и внешний вид)
- `aquasim/strategies.py` - стратегии добычи пищи
- `aquasim/entities/` - обитатели: `base.py` (базовый класс), `fish.py`, `plants.py`, `snail.py`
- `aquasim/factory.py` - фабрика создания обитателей
- `aquasim/aquarium.py` - управление обитателями, шаг симуляции и сбор статистики
- `aquasim/logger.py` - логгер симуляции
- `aquasim/engine.py` - движок симуляции
- `aquasim/exporter.py` - экспорт истории в CSV и JSON
- `tests/test_simulation.py` - модульные тесты
- `main.py` - точка входа (CLI)

## Запуск
```bash
python3 main.py --ticks 72 --seed 42
```

Дополнительные параметры:
- `--ticks-per-day 24` - количество тиков в одних сутках
- `--volume 120` - объем аквариума в литрах
- `--feed 10` - порция корма в начале каждых суток
- `--overfeed-day 2` - устроить перекорм на второй день (событие `OVERFEEDING`)
- `--export-csv report.csv` - сохранить историю симуляции в CSV
- `--export-json report.json` - сохранить историю симуляции в JSON
- `--vegan-guppy` - добавить гуппи и переключить ее на травоядную стратегию
- `--quiet` - отключить подробный лог

## Тесты
```bash
python3 -m unittest discover -s tests -v
```

## UML-диаграмма классов

```mermaid
classDiagram
    class LightPhase {
        <<enumeration>>
        DAY
        NIGHT
    }

    class AquariumEvent {
        <<enumeration>>
        NONE
        OVERFEEDING
        FILTER_FAILURE
        ALGAE_BLOOM
        HEATER_SPIKE
    }

    class WaterParameters {
        -float _temperature
        -float _ph
        -float _oxygen
        -float _ammonia
        -float _light_level
        -LightPhase _phase
        +is_comfortable(temp_range, ph_range) bool
    }

    class EnvironmentController {
        -int _ticks_per_day
        +update_environment(env, tick) AquariumEvent
    }

    class DietStrategy {
        <<abstract>>
        +find_food(aquarium)* float
    }

    class PredatorStrategy {
        +find_food(aquarium) float
    }

    class HerbivoreStrategy {
        +find_food(aquarium) float
    }

    class OmnivoreStrategy {
        +find_food(aquarium) float
    }

    class DetritivoreStrategy {
        +find_food(aquarium) float
    }

    class Metabolism {
        -float _energy
        -float _hunger
        +consume(nutrition) void
        +spend(amount) void
        +is_starving() bool
    }

    class Appearance {
        -str _color
        -float _size
        +grow(delta) void
        +fade() void
    }

    class AquaticEntity {
        <<abstract>>
        -str _name
        -float _health
        -int _age
        -bool _is_alive
        +live_tick(env) void
        +get_species()* str
    }

    class Fish {
        -float _max_size
        +set_diet(strategy) void
        +feed(aquarium) float
        +grow(env) void
    }

    class Guppy
    class Cichlid
    class Angelfish

    class Plant {
        -float _biomass
        +photosynthesize(light) float
        +grow(env) void
    }

    class Algae
    class Anubias

    class Snail {
        +clean(aquarium) float
    }

    class SpeciesFactory {
        +create_entity(species, name)$ AquaticEntity
        +get_available_species()$ list
    }

    class Aquarium {
        -str _name
        -float _volume
        -float _food
        -float _detritus
        +add_entity(entity) void
        +add_food(amount) void
        +remove_dead() int
        +step() dict
        +get_statistics() dict
    }

    class SimulationLogger {
        -bool _verbose
        +log(message) void
    }

    class SimulationEngine {
        -int _current_tick
        +run_tick() dict
        +run(ticks) list
    }

    class SimulationExporter {
        +to_csv(history, filepath)$ void
        +to_json(history, filepath)$ void
    }

    DietStrategy <|-- PredatorStrategy
    DietStrategy <|-- HerbivoreStrategy
    DietStrategy <|-- OmnivoreStrategy
    DietStrategy <|-- DetritivoreStrategy

    AquaticEntity <|-- Fish
    AquaticEntity <|-- Plant
    AquaticEntity <|-- Snail
    Fish <|-- Guppy
    Fish <|-- Cichlid
    Fish <|-- Angelfish
    Plant <|-- Algae
    Plant <|-- Anubias

    Fish *-- Metabolism : композиция
    Fish *-- Appearance : композиция
    Aquarium *-- WaterParameters : композиция

    Aquarium o-- AquaticEntity : агрегация
    Fish o-- DietStrategy : агрегация
    Snail o-- DietStrategy : агрегация

    SimulationEngine --> Aquarium : ассоциация
    SimulationEngine --> EnvironmentController : ассоциация
    SimulationEngine --> SimulationLogger : ассоциация
    WaterParameters --> LightPhase : ассоциация

    SpeciesFactory ..> AquaticEntity : зависимость
    EnvironmentController ..> WaterParameters : зависимость
    EnvironmentController ..> AquariumEvent : зависимость
    DietStrategy ..> Aquarium : зависимость
```
