# Блок-схема (ISO 5807, Mermaid)

```mermaid
flowchart TD
    S([Початок first_index]) --> IN[/Вхід: a, x/]
    IN --> C1{a є list і x є int ?}
    C1 -- Ні --> ERR1([Викинути TypeError])
    C1 -- Так --> C2{Елементи int і список відсортований ?}
    C2 -- Ні --> ERR2([Викинути TypeError або ValueError])
    C2 -- Так --> INIT[lo = 0, hi = len a]
    INIT --> LOOP{lo < hi ?}
    LOOP -- Так --> MID[mid = lo + hi // 2]
    MID --> C3{a mid < x ?}
    C3 -- Так --> INC[lo = mid + 1] --> LOOP
    C3 -- Ні --> DEC[hi = mid] --> LOOP
    LOOP -- Ні --> C4{lo < len a і a lo == x ?}
    C4 -- Так --> RET1[/Вивести: lo/] --> E([Кінець])
    C4 -- Ні --> RET2[/Вивести: -1/] --> E
```

| Ромб | Умова в коді (рядок `algo.py`) |
|---|---|
| `a є list і x є int ?` | `if not isinstance(a, list):` та `if isinstance(x, bool) ...` (рядки 14, 16) |
| `Елементи int і список відсортований ?` | `if i > 0 and a[i - 1] > val:` (рядок 22) |
| `lo < hi ?` | `while lo < hi:` (рядок 27) |
| `a mid < x ?` | `if a[mid] < x:` (рядок 29) |
| `lo < len a і a lo == x ?` | `if lo < len(a) and a[lo] == x:` (рядок 34) |
