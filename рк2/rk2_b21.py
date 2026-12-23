"""РК №2. Вариант Б21. Операторы и языки программирования."""

from collections import Counter
from dataclasses import dataclass
from operator import itemgetter


@dataclass
class Operator:
    id: int
    name: str
    usage_count: int
    language_id: int


@dataclass
class Language:
    id: int
    name: str


@dataclass
class OperatorLanguage:
    operator_id: int
    language_id: int


def query_b1(operators, languages):
    """Б1. Вернуть пары (оператор, язык) в порядке названий операторов."""
    pairs = [
        (op.name, lang.name)
        for op in operators
        for lang in languages
        if op.language_id == lang.id
    ]
    return sorted(pairs, key=itemgetter(0))


def query_b2(operators, languages):
    """Б2. Упорядочить языки по возрастанию числа операторов."""
    counts = Counter(op.language_id for op in operators)
    result = [(lang.name, counts[lang.id]) for lang in languages]
    return sorted(result, key=itemgetter(1))


def query_b3(operators, languages, operator_languages):
    """Б3. Найти все языки для каждого оператора с окончанием «ов»."""
    names = {lang.id: lang.name for lang in languages}
    return {
        op.name: [
            names[link.language_id]
            for link in operator_languages
            if link.operator_id == op.id and link.language_id in names
        ]
        for op in operators
        if op.name.casefold().endswith("ов")
    }


def solve():
    """Выполнить три запроса на исходных данных РК №1."""
    languages = [
        Language(1, "Python"),
        Language(2, "C++"),
        Language(3, "Pascal"),
    ]
    operators = [
        Operator(1, "Вызов", 120, 1),
        Operator(2, "Сдвиг разрядов", 25, 2),
        Operator(3, "Присваивание", 200, 1),
    ]
    operator_languages = [
        OperatorLanguage(1, 1),
        OperatorLanguage(1, 2),
        OperatorLanguage(2, 1),
        OperatorLanguage(2, 2),
        OperatorLanguage(3, 3),
    ]
    return (
        query_b1(operators, languages),
        query_b2(operators, languages),
        query_b3(operators, languages, operator_languages),
    )


def main():
    result_b1, result_b2, result_b3 = solve()
    print("Задание Б1")
    for name, language in result_b1:
        print(f"{name} - {language}")
    print("\nЗадание Б2")
    for language, count in result_b2:
        print(f"{language}: {count}")
    print("\nЗадание Б3")
    for name, names in result_b3.items():
        print(f"{name}: {', '.join(names)}")


if __name__ == "__main__":
    main()
