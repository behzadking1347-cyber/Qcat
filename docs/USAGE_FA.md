# راهنمای فارسی استفاده از Qcat

این سند نحوهٔ اجرای بازی نمونه، استفاده از دستور `ber` و آزمایش نسخهٔ جدید Qcat را توضیح می‌دهد.

## آماده‌سازی محیط محلی

برای آزمایش نسخه‌ای که هنوز در PyPI منتشر نشده است، ابتدا مخزن را دریافت کنید:

```bash
git clone https://github.com/behzadking1347-cyber/Qcat.git
cd Qcat
```

بهتر است برای هر آزمایش یک محیط مجازی بسازید:

```bash
python -m venv .venv
```

فعال‌سازی محیط مجازی در Linux و macOS:

```bash
source .venv/bin/activate
```

فعال‌سازی در Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

سپس Qcat را در حالت editable نصب کنید. این حالت باعث می‌شود تغییرات فایل‌های `src/qcat` بلافاصله در Python و دستور `ber` قابل مشاهده باشند:

```bash
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

## اجرای تست‌های خودکار

از ریشهٔ مخزن این دستور را اجرا کنید:

```bash
python -m pytest -q
```

اگر همه‌چیز درست باشد، خروجی شامل تعداد تست‌های موفق و عبارت `passed` خواهد بود. اجرای کامل تست‌ها، بهترین بررسی اولیه برای اطمینان از سالم‌بودن نسخهٔ جدید است.

برای بررسی syntax فایل‌های کتابخانه و بازی نمونه نیز می‌توانید از این دستور استفاده کنید:

```bash
python -m py_compile src/qcat/*.py examples/numpy_dodge.py
```

## اجرای بازی نمونهٔ Pygame و NumPy

بازی نمونه در مسیر `examples/numpy_dodge.py` قرار دارد و با استفاده از قابلیت‌های زیر نوشته شده است:

- بردار حرکت بازیکن با NumPy نرمال می‌شود تا سرعت حرکت در حرکت مورب افزایش پیدا نکند.
- موجودیت‌ها و حلقهٔ بازی با `Entity` و `QcatGame` ساخته شده‌اند.
- دشمنان با `set_velocity_towards` بازیکن را دنبال می‌کنند.
- منوی شروع، حالت توقف، حالت پایان بازی، امتیاز و رکورد ذخیره‌شده وجود دارد.

برای اجرا:

```bash
python examples/numpy_dodge.py
```

کلیدهای بازی:

- کلیدهای جهت‌دار: حرکت بازیکن
- `Enter` یا `Space`: شروع بازی از منوی اصلی
- `P`: توقف یا ادامهٔ بازی
- `R`: شروع دوباره پس از باخت
- `M`: بازگشت به منوی اصلی پس از باخت
- `Escape`: بستن پنجره

رکورد در فایل `.qcat_numpy_dodge_high_score.json` در پوشهٔ فعلی ذخیره می‌شود. برای انتخاب مسیر دیگر، متغیر محیطی `QCAT_HIGH_SCORE_FILE` را تنظیم کنید.

در Linux یا محیط‌های بدون نمایشگر، اجرای واقعی پنجرهٔ Pygame ممکن است ممکن نباشد. برای بررسی import و ساخت اشیای بازی می‌توانید از حالت headless استفاده کنید:

```bash
SDL_VIDEODRIVER=dummy python -c \
  "from qcat import QcatGame; print(QcatGame('test').size)"
```

## استفاده از ماشین‌حساب سریع `ber`

پس از نصب editable، دستور `ber` در همان محیط مجازی در دسترس است:

```bash
ber "2 + 3 * 4"
```

خروجی:

```text
14
```

چند نمونهٔ دیگر:

```bash
ber "sqrt(81) + 2**3"
ber "sin(pi / 2)"
ber "(25 - 5) / 4"
```

اگر `ber` را بدون عبارت اجرا کنید، وارد حالت تعاملی می‌شوید:

```bash
ber
```

سپس عبارت را بعد از `ber>` وارد کنید. برای خروج، `exit` یا `quit` بنویسید، یا در Linux و macOS کلیدهای `Ctrl-D` را فشار دهید.

توابع مجاز شامل `abs`، `ceil`، `cos`، `floor`، `round`، `sin`، `sqrt` و `tan` هستند. ثابت‌های `pi`، `e` و `tau` نیز پشتیبانی می‌شوند. موتور `ber` عبارت را با AST بررسی می‌کند و اجرای کد دلخواه Python را مجاز نمی‌کند.

همین قابلیت از داخل Python نیز قابل استفاده است:

```python
from qcat import calculate

result = calculate("sqrt(144) + 6")
print(result)
```

## آزمایش تغییرات جدید بدون نصب مجدد

اگر Qcat را با دستور زیر نصب کرده باشید، معمولاً برای تغییر کدهای داخل `src/qcat` نیازی به نصب دوباره نیست:

```bash
python -m pip install -e "."
```

برای تغییر dependencyها یا فایل `pyproject.toml`، نصب editable را دوباره اجرا کنید:

```bash
python -m pip install -e ".[dev]"
```

برای اطمینان از اینکه Python همان نسخهٔ محلی را استفاده می‌کند، این دستورات را اجرا کنید:

```bash
python -c "import qcat; print(qcat.__file__); print(qcat.__version__)"
which ber
ber "10 / 2"
```

در Windows به جای `which ber` از این دستور استفاده کنید:

```powershell
Get-Command ber
```

مسیر `qcat.__file__` باید به پوشهٔ checkout محلی شما اشاره کند، نه فقط به یک نصب قدیمی در `site-packages`.

## آزمایش بستهٔ قابل انتشار

برای بررسی همان فایل‌هایی که قرار است در PyPI منتشر شوند:

```bash
rm -rf build dist src/*.egg-info
python -m build
python -m twine check dist/*
```

سپس می‌توانید wheel محلی را در یک محیط آزمایشی جدا نصب کنید:

```bash
python -m venv /tmp/qcat-wheel-test
source /tmp/qcat-wheel-test/bin/activate
python -m pip install numpy pandas pygame
python -m pip install dist/qcat-*.whl
python -c "from qcat import calculate; print(calculate('2 + 2'))"
```

برای پایان کار محیط مجازی را ترک کنید:

```bash
deactivate
```
