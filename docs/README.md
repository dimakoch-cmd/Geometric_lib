# Geometric Lib — документация

## Общее описание решения

**Geometric Lib** — библиотека на Python для вычисления площади
и периметра геометрических фигур (круга, квадрата, прямоугольника и треугольника).

Каждая фигура представлена отдельным модулем. В модуле — две функции:
`area(...)` для площади и `perimeter(...)` для периметра.

### Структура проекта

- `circle.py` — круг
- `square.py` — квадрат
- `rectangle.py` — прямоугольник
- `triangle.py` — треугольник
- `docs/README.md` — данная документация

## Описание функций

### circle.py

#### `area(r)`

Принимает радиус `r`, возвращает площадь круга: `π * r²`.

**Пример вызова:**
```python
>>> from circle import area
>>> area(5)
78.53981633974483
```

#### `perimeter(r)'

Принимает радиус `r`, возвращает периметр круга: `2 * π * r`.

**Пример вызова:**
```python
>>> from circle import perimeter
>>> perimeter(5)
31.41592653589793
```

### square.py

#### `area(a)`

Принимает ребро `a`, возвращает площадь квадрата: `a²`.

**Пример вызова:**
```python
>>> from square import area
>>> area(5)
25.0
```

#### `perimeter(a)`

Принимает ребро `a`, возвращает периметр квадрата: `4 * a`.

**Пример вызова:**
```python
>>> from square import perimeter
>>> perimeter(5)
20.0
```

### rectangle.py

#### `area(a, b)`

Принимает смежные ребрa `a` и `b`, возвращает площадь прямоугольника: `a * b`.

**Пример вызова:**
```python
>>> from rectangle import area
>>> area(5, 9)
45.0
```

#### `perimeter(a, b)`

Принимает смежные ребрa `a` и `b`, возвращает периметр прямоугольника: `2 * (a + b)`.

**Пример вызова:**
```python
>>> from rectangle import perimeter
>>> perimeter(5, 9)
28.0
```

### triangle.py

#### `area(a, h)`

Принимает основание `a` и высоту `h`, возвращает площадь треугольника: `a * h / 2`.

**Пример вызова:**
```python
>>> from triangle import area
>>> area(5, 8)
20.0
```

#### `perimeter(a, b, c)`

Принимает ребра `a`, `b` и `с`, возвращает периметр треугольника: `a + b + с`.

**Пример вызова:**
```python
>>> from triangle import perimeter
>>> perimeter(5, 9, 7)
21.0
```

##История изменения проекта
- 9aea9d2 "README update"
- c5eeab0 "Tests has been added"
- 22965f1 "Documentation has been added"
- ce30209 "Fix first file"
- 1fbda4d "Add new .py file" - добавление файла rectangle.py
- ce30209 "Fix first file" - Исправление ошибки в файле rectangle.py и добаление нового файла triangle.py 

# Math formulas
## Area
- Circle: S = πR²
- Rectangle: S = ab
- Square: S = a²

## Perimeter
- Circle: P = 2πR
- Rectangle: P = 2a + 2b
- Square: P = 4a

## Тесты

Для библиотеки есть unit-тесты на `unittest` (папка `tests/`).
Тестами покрыты функции всех фигур: круг, квадрат, прямоугольник, треугольник.

| Файл | Что проверяет |
|---|---|
| `tests/test_circle.py` | круг: площадь и периметр |
| `tests/test_square.py` | квадрат: площадь и периметр |
| `tests/test_rectangle.py` | прямоугольник: площадь и периметр |
| `tests/test_triangle.py` | треугольник: площадь и периметр |

### Запуск

Команды выполняются из корня репозитория:

```bash
python3 -m unittest -v                          # все тесты
python3 -m unittest -v tests.test_rectangle     # тесты одной фигуры
```

Ожидаемый результат: `Ran 20 tests ... OK`.
