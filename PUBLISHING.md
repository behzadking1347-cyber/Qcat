# انتشار Qcat در PyPI

این راهنما برای انتشار نسخهٔ `0.3.0` یا نسخه‌های بعدی نوشته شده است.

## ۱. ساخت حساب و توکن

در [PyPI](https://pypi.org/) حساب بسازید و از بخش Account settings یک API token ایجاد کنید. برای آزمایش اولیه از [TestPyPI](https://test.pypi.org/) و توکن جداگانهٔ آن استفاده کنید. توکن را داخل Git commit، README یا فایل پروژه قرار ندهید.

## ۲. آماده‌سازی محیط

```bash
python -m pip install --upgrade build twine
python -m pip install -e ".[dev]"
python -m pytest
```

## ۳. افزایش نسخه

PyPI یک شمارهٔ نسخه را دوباره قبول نمی‌کند. قبل از هر انتشار مقدار `version` در `pyproject.toml` را به نسخه‌ای جدید تغییر دهید. نسخهٔ فعلی این پروژه `0.3.0` است.

## ۴. ساخت بسته

خروجی‌های قبلی را پاک کنید و بسته‌ها را بسازید:

```bash
rm -rf build dist src/*.egg-info
python -m build
```

دو فایل در پوشهٔ `dist/` ساخته می‌شود: یک فایل `.whl` و یک فایل `.tar.gz`.

## ۵. بررسی بسته

```bash
python -m twine check dist/*
```

اگر پیام `PASSED` برای همهٔ فایل‌ها دیدید، بسته از نظر metadata آمادهٔ ارسال است.

## ۶. ارسال به TestPyPI

```bash
python -m twine upload --repository testpypi dist/*
```

نام کاربری را `__token__` وارد کنید و مقدار توکن TestPyPI را با `pypi-` شروع کنید. سپس در یک محیط جداگانه نصب را امتحان کنید:

```bash
python -m venv /tmp/qcat-test
source /tmp/qcat-test/bin/activate
python -m pip install numpy pandas pygame
python -m pip install --index-url https://test.pypi.org/simple/ \
  --no-deps qcat
ber "2 + 3 * 4"
python -c "from qcat import calculate; print(calculate('sqrt(81)'))"
```

برای TestPyPI از `--no-deps` استفاده کنید و وابستگی‌ها را جداگانه از PyPI نصب کنید. راهنمای رسمی دربارهٔ خطر ترکیب دو index در یک دستور توضیح داده است: [Using TestPyPI](https://packaging.python.org/guides/using-testpypi/).

## ۷. ارسال نسخهٔ نهایی به PyPI

```bash
python -m twine upload dist/*
```

بعد از پردازش PyPI، کاربران می‌توانند نصب کنند:

```bash
python -m pip install qcat
```

برای نصب نسخهٔ مشخص:

```bash
python -m pip install qcat==0.3.0
```

## استفاده از فایل تنظیمات به‌جای واردکردن توکن

برای جلوگیری از واردکردن توکن در هر بار ارسال، فایل `~/.pypirc` را فقط روی رایانهٔ شخصی خود بسازید و دسترسی آن را محدود کنید:

```ini
[distutils]
index-servers =
    pypi
    testpypi

[pypi]
repository = https://upload.pypi.org/legacy/
username = __token__
password = pypi-توکن-واقعی

[testpypi]
repository = https://test.pypi.org/legacy/
username = __token__
password = pypi-توکن-testpypi
```

```bash
chmod 600 ~/.pypirc
```

فایل `.pypirc` را به Git اضافه نکنید. برای انتشارهای بعدی، ابتدا نسخه را افزایش دهید، تست‌ها را اجرا کنید، خروجی `dist/` را تازه بسازید و سپس همان روند بررسی و ارسال را تکرار کنید.

## انتشار خودکار از GitHub Actions

برای مخزن عمومی، روش امن‌تر [Trusted Publishing](https://docs.pypi.org/trusted-publishers/) است. در این روش PyPI به GitHub Actions اعتماد می‌کند و توکن کوتاه‌عمر تولید می‌شود؛ توکن دائمی در Secrets مخزن ذخیره نمی‌شود. برای تنظیم آن، ابتدا در PyPI یک Trusted Publisher برای repository و workflow خود بسازید، سپس workflow رسمی انتشار را به GitHub اضافه کنید.
