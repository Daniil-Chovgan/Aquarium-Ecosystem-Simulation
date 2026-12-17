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
- **Полиморфизм событий:** вместо перечисления-идентификатора используется иерархия классов `AquariumEvent` → `NoEvent`, `OverfeedingEvent`, `RandomEnvironmentEvent` (`HeaterSpikeEvent`, `FilterFailureEvent`, `AlgaeBloomEvent`). Каждое событие само проверяет условие срабатывания, применяет своё воздействие и задаёт приоритет; движок, аквариум и контроллер среды не используют ветвлений по виду события.

## Структура проекта
- `aquasim/enums.py` - перечисление `LightPhase`
- `aquasim/events.py` - полиморфная иерархия событий аквариума и среды
- `aquasim/water.py` - модель параметров воды
- `aquasim/environment.py` - контроллер среды: суточный цикл и розыгрыш случайных событий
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
        <<abstract>>
        +str code
        +int priority
        +apply(aquarium)* void
        +is_triggered(aquarium) bool
        +try_trigger(aquarium) bool
    }

    class NoEvent {
        +apply(aquarium) void
    }

    class OverfeedingEvent {
        +is_triggered(aquarium) bool
        +apply(aquarium) void
    }

    class RandomEnvironmentEvent {
        <<abstract>>
        +float probability
        +chance float
        +is_possible(aquarium) bool
    }

    class HeaterSpikeEvent {
        +apply(aquarium) void
    }

    class FilterFailureEvent {
        +apply(aquarium) void
    }

    class AlgaeBloomEvent {
        +is_possible(aquarium) bool
        +apply(aquarium) void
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
        -RandomEnvironmentEvent[] _events
        +update_environment(aquarium, tick) AquariumEvent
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
        -AquariumEvent[] _local_events
        -AquariumEvent _last_event
        +add_entity(entity) void
        +add_food(amount) void
        +add_detritus(amount) void
        +remove_dead() int
        +last_event AquariumEvent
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

    AquariumEvent <|-- NoEvent
    AquariumEvent <|-- OverfeedingEvent
    AquariumEvent <|-- RandomEnvironmentEvent
    RandomEnvironmentEvent <|-- HeaterSpikeEvent
    RandomEnvironmentEvent <|-- FilterFailureEvent
    RandomEnvironmentEvent <|-- AlgaeBloomEvent

    Fish *-- Metabolism : композиция
    Fish *-- Appearance : композиция
    Aquarium *-- WaterParameters : композиция
    Aquarium o-- AquariumEvent : агрегация локальных событий
    EnvironmentController o-- RandomEnvironmentEvent : агрегация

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
    AquariumEvent ..> Aquarium : зависимость
    DietStrategy ..> Aquarium : зависимость
```
