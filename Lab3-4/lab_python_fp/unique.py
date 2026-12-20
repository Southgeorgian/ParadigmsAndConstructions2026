class Unique:
    """Итератор, сохраняющий первое вхождение каждого элемента."""

    def __init__(self, items, **kwargs):
        self.items = iter(items)
        self.ignore_case = kwargs.get("ignore_case", False)
        self.seen = set()
        self.unhashable = []

    def __iter__(self):
        return self

    def __next__(self):
        for item in self.items:
            key = item
            if self.ignore_case and isinstance(item, str):
                key = item.casefold()

            try:
                if key in self.seen:
                    continue
                self.seen.add(key)
            except TypeError:
                # Списки и словари нельзя добавить в множество.
                if key in self.unhashable:
                    continue
                self.unhashable.append(key)
            return item
        raise StopIteration


if __name__ == "__main__":
    if __package__:
        from .gen_random import gen_random
    else:
        from gen_random import gen_random

    print(list(Unique([1, 1, 1, 1, 1, 2, 2, 2, 2, 2])))
    print(list(Unique(gen_random(10, 1, 3))))

    data = ["a", "A", "b", "B", "a", "A", "b", "B"]
    print(list(Unique(data)))
    print(list(Unique(data, ignore_case=True)))
    print(list(Unique(["МИР", "мир", "Мир"], ignore_case=True)))
