"""Лабораторна робота 1. Варіант 13: Перше входження двійковим пошуком."""


def first_index(a: list[int], x: int) -> int:
    """Знайти індекс першого входження значення у відсортованому списку двійковим пошуком.

    Передумови:
        - a є списком list[int] (елементи — int, не bool), відсортованим за неспаданням.
        - x є цілим числом int (не bool).
    Постумови:
        - Якщо x є в a, повертається найменший індекс idx >= 0 такий, що a[idx] == x.
        - Якщо x відсутній у a (зокрема для []), повертається -1.
    """
    if not isinstance(a, list):
        raise TypeError("Аргумент a має бути списком (list).")
    if isinstance(x, bool) or not isinstance(x, int):
        raise TypeError("Аргумент x має бути цілим числом (int, не bool).")

    for i, val in enumerate(a):
        if isinstance(val, bool) or not isinstance(val, int):
            raise TypeError("Усі елементи списку a мають бути цілими числами (int, не bool).")
        if i > 0 and a[i - 1] > val:
            raise ValueError("Список a має бути відсортованим за неспаданням.")

    lo = 0
    hi = len(a)
    while lo < hi:
        mid = (lo + hi) // 2
        if a[mid] < x:
            lo = mid + 1
        else:
            hi = mid

    if lo < len(a) and a[lo] == x:
        return lo
    return -1


def first_index_counted(a: list[int], x: int) -> tuple[int, int]:
    """Двійковий пошук з підрахунком порівнянь у циклі пошуку (O(log n))."""
    comparisons = 0
    lo = 0
    hi = len(a)
    while lo < hi:
        mid = (lo + hi) // 2
        comparisons += 1  # порівняння a[mid] < x
        if a[mid] < x:
            lo = mid + 1
        else:
            hi = mid

    comparisons += 1  # фінальна перевірка a[lo] == x
    if lo < len(a) and a[lo] == x:
        return lo, comparisons
    return -1, comparisons


def _run_tests() -> None:
    # 1. Контрольний приклад з варіанта 13
    assert first_index([1, 2, 2, 2, 5], 2) == 1
    # 2. Порожній список (граничний)
    assert first_index([], 5) == -1
    # 3. Один елемент (знайдено і не знайдено)
    assert first_index([7], 7) == 0
    assert first_index([7], 3) == -1
    # 4. Перше входження на самому початку (усі дублікати)
    assert first_index([4, 4, 4, 4], 4) == 0
    # 5. Перше входження в кінці списку
    assert first_index([1, 2, 3, 9, 9], 9) == 3
    # 6. Значення менше за мінімум і більше за максимум
    assert first_index([10, 20, 30], 5) == -1
    assert first_index([10, 20, 30], 50) == -1
    # 7. Значення між елементами (відсутнє)
    assert first_index([10, 20, 30], 15) == -1
    # 8. Від'ємні числа
    assert first_index([-10, -5, -5, 0, 3], -5) == 1
    # 9. Великий список (1000 елементів)
    big = [i // 2 for i in range(1000)]
    assert first_index(big, 250) == 500

    # 10–15. Недопустимий вхід
    for bad_a in ((1, 2, 3), None, "123", [1, "2", 3], [1, True, 3]):
        try:
            first_index(bad_a, 1)  # type: ignore[arg-type]
        except TypeError:
            pass
        else:
            raise AssertionError(f"Очікувався TypeError для a={bad_a!r}")

    for bad_x in (None, "2", True, 2.5):
        try:
            first_index([1, 2, 3], bad_x)  # type: ignore[arg-type]
        except TypeError:
            pass
        else:
            raise AssertionError(f"Очікувався TypeError для x={bad_x!r}")

    try:
        first_index([3, 1, 2], 1)
    except ValueError:
        pass
    else:
        raise AssertionError("Очікувався ValueError для невідсортованого списку")


if __name__ == "__main__":
    _run_tests()
    print("усі тести пройдено")

    for size in (10, 1000, 1_000_000):
        arr = list(range(size))
        idx, cmp_count = first_index_counted(arr, size - 1)
        assert idx == size - 1
        print(f"size={size}: comparisons={cmp_count}")
