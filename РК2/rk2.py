"""РК2. Дирижёр и оркестр. Предметная область 17, вариант Г."""

from collections import defaultdict
from dataclasses import dataclass


@dataclass
class Orchestra:
    id: int
    name: str


@dataclass
class Conductor:
    id: int
    fullname: str
    experience_years: int
    orchestra_id: int  # Основной оркестр


@dataclass
class OrchestraConductorLink:
    """Связь дирижёра с оркестром, в котором он дирижировал."""
    conductor_id: int
    orchestra_id: int


def create_test_data():
    orchestras = [
        Orchestra(1, "Академический симфонический"),
        Orchestra(2, "Большой театр"),
        Orchestra(3, "Австрийский филармонический"),
        Orchestra(4, "Джазовый бэнд"),
    ]
    conductors = [
        Conductor(1, "Иванов И.И.", 15, 1),
        Conductor(2, "Петров П.П.", 8, 2),
        Conductor(3, "Сидоров С.С.", 20, 1),
        Conductor(4, "Смит Дж.", 12, 3),
        Conductor(5, "Вагнер Р.", 25, 3),
    ]
    links = [
        OrchestraConductorLink(1, 1),
        OrchestraConductorLink(3, 1),
        OrchestraConductorLink(2, 2),
        OrchestraConductorLink(4, 3),
        OrchestraConductorLink(5, 3),
        OrchestraConductorLink(2, 4),
    ]
    return orchestras, conductors, links


def group_by_orchestra(
    orchestras: list[Orchestra], conductors: list[Conductor]
) -> list[tuple[str, list[Conductor]]]:
    """Группирует дирижёров по основному оркестру."""
    groups = defaultdict(list)
    for c in conductors:
        groups[c.orchestra_id].append(c)
    return [(o.name, groups[o.id]) for o in orchestras]


def query_1(
    orchestras: list[Orchestra], conductors: list[Conductor]
) -> list[tuple[str, list[tuple[str, int]]]]:
    """Оркестры на «А» и их дирижёры с указанием стажа."""
    result = []
    for name, members in group_by_orchestra(orchestras, conductors):
        if name.startswith("А"):
            people = [(c.fullname, c.experience_years) for c in members]
            result.append((name, people))
    return result


def query_2(
    orchestras: list[Orchestra], conductors: list[Conductor]
) -> list[tuple[str, int]]:
    """Оркестры в порядке убывания максимального стажа."""
    result = []
    for name, members in group_by_orchestra(orchestras, conductors):
        years = (c.experience_years for c in members)
        result.append((name, max(years, default=0)))
    return sorted(result, key=lambda row: row[1], reverse=True)


def query_3(
    orchestras: list[Orchestra],
    conductors: list[Conductor],
    links: list[OrchestraConductorLink],
) -> list[tuple[str, str]]:
    """Все пары «оркестр — дирижёр» по названию оркестра."""
    orch_names = {o.id: o.name for o in orchestras}
    cond_names = {c.id: c.fullname for c in conductors}
    pairs = [
        (orch_names[link.orchestra_id], cond_names[link.conductor_id])
        for link in links
    ]
    return sorted(pairs, key=lambda row: row[0])


def main() -> None:
    orchestras, conductors, links = create_test_data()
    print("Данные загружены:")
    print(f"Оркестров: {len(orchestras)}")
    print(f"Дирижеров: {len(conductors)}")

    print("\n--- Запрос 1: Оркестры на 'А' и их дирижеры ---")
    for name, people in query_1(orchestras, conductors):
        print(f"Оркестр: {name}")
        if not people:
            print("  (Нет дирижеров)")
        for fullname, years in people:
            print(f"  - {fullname} (стаж: {years} лет)")

    print("\n--- Запрос 2: Оркестры по макс. стажу дирижера ---")
    for name, years in query_2(orchestras, conductors):
        print(f"{name}: макс. стаж {years} лет")

    print("\n--- Запрос 3: Связи многие-ко-многим (по оркестрам) ---")
    for name, fullname in query_3(orchestras, conductors, links):
        print(f"Оркестр: {name:35} | Дирижер: {fullname}")


if __name__ == "__main__":
    main()
