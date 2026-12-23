"""Модульные тесты запросов Б1, Б2 и Б3."""

import unittest

from rk2_b21 import Language, Operator, OperatorLanguage, query_b1, query_b2, query_b3


class TestB21(unittest.TestCase):
    def setUp(self):
        self.languages = [
            Language(1, "Python"),
            Language(2, "C++"),
            Language(3, "Pascal"),
        ]
        self.operators = [
            Operator(1, "Вызов", 120, 1),
            Operator(2, "Сдвиг разрядов", 25, 2),
            Operator(3, "Присваивание", 200, 1),
        ]

    def test_b1(self):
        """Пары отсортированы по названию оператора."""
        expected = [
            ("Вызов", "Python"),
            ("Присваивание", "Python"),
            ("Сдвиг разрядов", "C++"),
        ]
        self.assertEqual(query_b1(self.operators, self.languages), expected)

    def test_b2(self):
        """Учитываются и языки без операторов, результат упорядочен по количеству."""
        expected = [("Pascal", 0), ("C++", 1), ("Python", 2)]
        self.assertEqual(query_b2(self.operators, self.languages), expected)

    def test_b3(self):
        """Окончание «ов» проверяется без учёта регистра, языки берутся из связей."""
        links = [
            OperatorLanguage(1, 1), OperatorLanguage(1, 2),
            OperatorLanguage(2, 1), OperatorLanguage(2, 2),
            OperatorLanguage(3, 3),
        ]
        expected = {"Вызов": ["Python", "C++"], "Сдвиг разрядов": ["Python", "C++"]}
        self.assertEqual(query_b3(self.operators, self.languages, links), expected)

        self.operators[0].name = "ВЫЗОВ"
        expected = {"ВЫЗОВ": ["Python", "C++"], "Сдвиг разрядов": ["Python", "C++"]}
        self.assertEqual(query_b3(self.operators, self.languages, links), expected)


if __name__ == "__main__":
    unittest.main()
