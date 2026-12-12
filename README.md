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
