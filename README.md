# Qcat

**Qcat** یک جعبه‌ابزار توسعه‌پذیر پایتون برای آموزش و ساخت پروژه‌های کوچک در چهار حوزه است: بازی دوبعدی با **Pygame**، محاسبات عددی با **NumPy**، تحلیل داده با **Pandas** و رسم پارامتریک با **Turtle**.

## نصب

```bash
python -m pip install git+https://github.com/behzadking1347-cyber/Qcat.git
```

برای توسعه:

```bash
git clone https://github.com/behzadking1347-cyber/Qcat.git
cd Qcat
python -m pip install -e ".[dev]"
python -m pytest
```

## بازی دوبعدی با Pygame

```python
import pygame
from qcat import Entity, QcatGame

game = QcatGame(title="بازی من", size=(800, 600), background=(20, 24, 35))
player = game.add(Entity(100, 100, 48, 48, color=(70, 210, 150), speed=260))

def update(game, dt):
    keys = pygame.key.get_pressed()
    player.vx = (keys[pygame.K_RIGHT] - keys[pygame.K_LEFT]) * player.speed
    player.vy = (keys[pygame.K_DOWN] - keys[pygame.K_UP]) * player.speed
    player.keep_inside(pygame.Rect((0, 0), game.size))

def event(game, event):
    if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
        print("پرش!")

game.run(on_update=update, on_event=event)
```

قابلیت‌های `Entity` شامل `center`، `move`، `keep_inside`، `set_velocity_towards`، `collides_with` و `visible` است. در `QcatGame` نیز `add`، `remove`، `clear`، `find` و `stop` در دسترس‌اند.

## محاسبات و بردارها

```python
from qcat import angle_between, distance, move_towards, normalize, rotate

print(distance((0, 0), (3, 4)))
print(normalize((3, 4)))
print(angle_between((1, 0), (0, 1)))
print(rotate((1, 0), 3.14159 / 2))
print(move_towards((0, 0), (10, 0), 3))
```

ابزارهای دیگر شامل `clamp`، `lerp`، `dot`، `random_unit_vector` و `random_point_in_circle` هستند.

## محاسبه‌گر سریع ber

پس از نصب Qcat، دستور `ber` برای محاسبهٔ عبارت‌های ریاضی در ترمینال در دسترس است:

```bash
ber "2 + 3 * 4"
ber "sqrt(81) + 2**3"
ber "sin(pi / 2)"
```

برای حالت تعاملی، دستور را بدون عبارت اجرا کنید. `ber` فقط عملگرها و توابع ریاضی مجاز را پردازش می‌کند و کد پایتون دلخواه اجرا نمی‌کند. از توابع `abs`، `ceil`، `cos`، `floor`، `round`، `sin`، `sqrt` و `tan` و ثابت‌های `pi`، `e` و `tau` پشتیبانی می‌شود.

## بازی نمونهٔ Pygame و NumPy

فایل `examples/numpy_dodge.py` یک بازی کوچک است. بازیکن با کلیدهای جهت‌دار حرکت می‌کند و باید از مربع‌های قرمز دور بماند. در این مثال، NumPy برای نرمال‌سازی بردار حرکت و Qcat برای موجودیت‌ها، محدودسازی صفحه و دنبال‌کردن بازیکن استفاده شده است:

```bash
python examples/numpy_dodge.py
```

## انتشار در PyPI

راهنمای کامل انتشار، ساخت توزیع، تست در TestPyPI و ارسال نسخهٔ نهایی در فایل [`PUBLISHING.md`](PUBLISHING.md) قرار دارد.

## داده با Pandas

```python
from qcat import clean_numeric, group_summary, load_csv, normalize_columns, save_json

scores = clean_numeric(load_csv("scores.csv"), columns=["score"])
scores = normalize_columns(scores, columns=["score"])
print(group_summary(scores, by="level", value="score"))
save_json(scores, "scores.json")
```

توابع داده شامل `load_csv`، `load_json`، `moving_average`، `summarize`، `clean_numeric`، `normalize_columns`، `group_summary` و `save_json` هستند.

## رسم با Turtle

```python
import turtle
from qcat import regular_polygon, spiral, star

pen = turtle.Turtle()
regular_polygon(pen, sides=6, length=80)
pen.penup(); pen.goto(-200, 0); pen.pendown()
star(pen, points=5, length=120)
pen.penup(); pen.goto(100, 0); pen.pendown()
spiral(pen, turns=25, step=3)
turtle.done()
```

`polygon_points` و `draw_polygon` هم برای تولید و رسم چندضلعی از روی مختصات مناسب‌اند.

## ساختار پروژه

```text
src/qcat/
  data.py          # ابزارهای Pandas
  game.py          # حلقه و موجودیت‌های Pygame
  mathx.py         # عملیات NumPy و برداری
  calculator.py    # موتور امن محاسبه‌گر ber
  cli.py           # رابط خط فرمان ber
  turtle_tools.py  # شکل‌های Turtle
examples/
  numpy_dodge.py   # بازی نمونهٔ Pygame و NumPy
 tests/             # تست‌های واحد
```

Qcat یک موتور کامل بازی نیست؛ هدف آن ارائهٔ اجزای کوچک، قابل‌فهم و قابل‌ترکیب برای پروژه‌های آموزشی و نمونه‌های اولیه است.

## مجوز

این پروژه تحت مجوز BSD 3-Clause منتشر شده است؛ فایل `LICENSE` را ببینید.
