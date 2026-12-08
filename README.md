# Qcat

Qcat is a Python toolkit for small educational projects and prototypes involving 2D games, numerical computation, tabular data, and turtle graphics. It provides a compact API built on Pygame, NumPy, Pandas, and the Python standard library.

راهنمای فارسی اجرای بازی نمونه، استفاده از ماشین‌حساب `ber` و تست محلی نسخهٔ جدید در [docs/USAGE_FA.md](docs/USAGE_FA.md) قرار دارد.

## Installation

Install the latest published release from PyPI:

```bash
python -m pip install qcat
```

Install the current GitHub version:

```bash
python -m pip install git+https://github.com/behzadking1347-cyber/Qcat.git
```

For local development:

```bash
git clone https://github.com/behzadking1347-cyber/Qcat.git
cd Qcat
python -m pip install -e ".[dev]"
python -m pytest
```

## Pygame game loop

```python
import pygame
from qcat import Entity, QcatGame

game = QcatGame(title="Example", size=(800, 600), background=(20, 24, 35))
player = game.add(Entity(100, 100, 48, 48, color=(70, 210, 150), speed=260))


def update(game, dt):
    keys = pygame.key.get_pressed()
    player.vx = (keys[pygame.K_RIGHT] - keys[pygame.K_LEFT]) * player.speed
    player.vy = (keys[pygame.K_DOWN] - keys[pygame.K_UP]) * player.speed
    player.keep_inside(pygame.Rect((0, 0), game.size))


def handle_event(game, event):
    if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
        print("Action triggered")


game.run(on_update=update, on_event=handle_event)
```

`Entity` supports movement, collision checks, visibility, boundary clamping, centers, and target-directed velocity. `QcatGame` supports entity management, event callbacks, custom drawing, and controlled shutdown.

## NumPy utilities

```python
from qcat import angle_between, distance, move_towards, normalize, rotate

print(distance((0, 0), (3, 4)))
print(normalize((3, 4)))
print(angle_between((1, 0), (0, 1)))
print(rotate((1, 0), 3.14159 / 2))
print(move_towards((0, 0), (10, 0), 3))
```

Additional helpers include `clamp`, `lerp`, `dot`, `random_unit_vector`, and `random_point_in_circle`.

## The `ber` calculator command

Installing Qcat provides the `ber` command for quick mathematical calculations:

```bash
ber "2 + 3 * 4"
ber "sqrt(81) + 2**3"
ber "sin(pi / 2)"
```

Running `ber` without an expression starts an interactive prompt. The evaluator accepts arithmetic operators, selected mathematical functions, and the constants `pi`, `e`, and `tau`. It rejects arbitrary Python code.

The same evaluator is available in Python:

```python
from qcat import calculate

result = calculate("sqrt(144) + 6")
print(result)  # 18.0
```

## Extended Pygame and NumPy example

`examples/numpy_dodge.py` is a complete small survival game. It demonstrates normalized NumPy movement vectors, Qcat entities, target-directed enemy movement, a title menu, pause and game-over states, score tracking, restart controls, and persistent high-score storage.

Run it from the repository root:

```bash
python examples/numpy_dodge.py
```

Controls:

- Arrow keys: move the player.
- Enter or Space: start from the title menu.
- P: pause or resume the game.
- R: restart after game over.
- M: return to the title menu after game over.
- Escape: close the window.

The high score is saved to `.qcat_numpy_dodge_high_score.json` in the current directory. Set `QCAT_HIGH_SCORE_FILE` to choose another location.

## Pandas utilities

```python
from qcat import clean_numeric, group_summary, load_csv, normalize_columns, save_json

scores = clean_numeric(load_csv("scores.csv"), columns=["score"])
scores = normalize_columns(scores, columns=["score"])
print(group_summary(scores, by="level", value="score"))
save_json(scores, "scores.json")
```

The data module also provides `load_json`, `moving_average`, and `summarize`.

## Turtle utilities

```python
import turtle
from qcat import regular_polygon, spiral, star

pen = turtle.Turtle()
regular_polygon(pen, sides=6, length=80)
star(pen, points=5, length=120)
spiral(pen, turns=25, step=3)
turtle.done()
```

## Publishing

The repository contains a GitHub Actions workflow for PyPI Trusted Publishing. See [PUBLISHING.md](PUBLISHING.md) for the required PyPI publisher configuration and release commands.

## License

Qcat is distributed under the BSD 3-Clause License. See [LICENSE](LICENSE).
