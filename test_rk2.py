"""Модульные тесты трёх запросов варианта Г."""

import unittest

from rk2 import Orchestra, create_test_data, query_1, query_2, query_3


class TestQueries(unittest.TestCase):
    def setUp(self):
        self.orchestras, self.conductors, self.links = create_test_data()

    def test_query_1_prefix(self):
        # Оркестр на «А» без дирижёров тоже должен попасть в результат.
        self.orchestras.append(Orchestra(5, "Альтаир"))
        expected = [
            ("Академический симфонический", [
                ("Иванов И.И.", 15), ("Сидоров С.С.", 20)
            ]),
            ("Австрийский филармонический", [
                ("Смит Дж.", 12), ("Вагнер Р.", 25)
            ]),
            ("Альтаир", []),
        ]
        actual = query_1(self.orchestras, self.conductors)
        self.assertEqual(actual, expected)

    def test_query_2_max(self):
        # У одного оркестра самый опытный дирижёр стоит первым.
        self.conductors[0], self.conductors[2] = (
            self.conductors[2], self.conductors[0]
        )
        expected = [
            ("Австрийский филармонический", 25),
            ("Академический симфонический", 20),
            ("Большой театр", 8),
            ("Джазовый бэнд", 0),
        ]
        actual = query_2(self.orchestras, self.conductors)
        self.assertEqual(actual, expected)

    def test_query_3_links(self):
        expected = [
            ("Австрийский филармонический", "Смит Дж."),
            ("Австрийский филармонический", "Вагнер Р."),
            ("Академический симфонический", "Иванов И.И."),
            ("Академический симфонический", "Сидоров С.С."),
            ("Большой театр", "Петров П.П."),
            ("Джазовый бэнд", "Петров П.П."),
        ]
        actual = query_3(self.orchestras, self.conductors, self.links)
        self.assertEqual(actual, expected)


if __name__ == "__main__":
    unittest.main(verbosity=2)
