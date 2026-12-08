# انتشار Qcat در PyPI

این راهنما روش انتشار خودکار Qcat در PyPI با استفاده از GitHub Actions و PyPI Trusted Publishing را توضیح می‌دهد. فایل workflow پروژه در مسیر `.github/workflows/publish.yml` قرار دارد.

با این تنظیمات، هر بار که یک تگ با الگوی `v*` به GitHub ارسال شود، GitHub Actions بسته را تست و build می‌کند و سپس آن را بدون استفاده از رمز عبور یا توکن دائمی در PyPI منتشر می‌کند.

## Trusted Publishing چیست؟

Trusted Publishing از اعتبار کوتاه‌مدت OpenID Connect بین GitHub Actions و PyPI استفاده می‌کند. در این روش لازم نیست یک API token دائمی PyPI را در Secrets گیت‌هاب ذخیره کنید.

برای آشنایی بیشتر، مستندات رسمی [PyPI Trusted Publishers](https://docs.pypi.org/trusted-publishers/) و [راهنمای Python Packaging](https://packaging.python.org/guides/publishing-package-distribution-releases-using-github-actions-ci-cd-workflows/) را ببینید.

## تنظیم Trusted Publisher در PyPI

ابتدا پروژهٔ Qcat را در [PyPI](https://pypi.org/) بسازید یا مطمئن شوید که مالک آن هستید. سپس در تنظیمات پروژه، بخش **Publishing** یا **Trusted Publishers** را باز کنید و یک publisher جدید از نوع GitHub Actions اضافه کنید.

مقادیر زیر را دقیقاً وارد کنید:

- **Owner:** `behzadking1347-cyber`
- **Repository:** `Qcat`
- **Workflow filename:** `publish.yml`
- **Environment name:** `pypi`

نام فایل workflow فقط `publish.yml` است، نه مسیر کامل `.github/workflows/publish.yml`.

مقدارهای بالا باید دقیقاً با مخزن و فایل workflow مطابقت داشته باشند. اگر یکی از آن‌ها اشتباه باشد، PyPI هویت GitHub Actions را قبول نمی‌کند.

## ساخت environment در GitHub

در صفحهٔ مخزن GitHub به مسیر زیر بروید:

```text
Settings → Environments → New environment
```

یک environment با نام زیر بسازید:

```text
pypi
```

می‌توانید برای این environment گزینهٔ **Required reviewers** را فعال کنید تا انتشار نهایی قبل از اجرا به تأیید دستی نیاز داشته باشد.

برای Trusted Publishing این پروژه به `PYPI_API_TOKEN` یا Secret مشابه نیاز نیست. سطح دسترسی `id-token: write` در خود workflow تنظیم شده است.

## آماده‌سازی نسخهٔ جدید

شمارهٔ نسخه در `pyproject.toml` قرار دارد. PyPI یک شمارهٔ نسخهٔ تکراری را دوباره قبول نمی‌کند. بنابراین قبل از هر انتشار باید نسخه را افزایش دهید.

برای نمونه:

```toml
version = "0.3.0"
```

سپس محیط توسعه و تست‌ها را اجرا کنید:

```bash
python -m pip install -e ".[dev]"
python -m pytest -q
python -m build
python -m twine check dist/*
```

دستور `python -m build` باید دو فایل در پوشهٔ `dist/` تولید کند:

- یک فایل `*.whl`
- یک فایل `*.tar.gz`

## انتشار با تگ Git

پس از تغییر نسخه و موفقیت تست‌ها، تغییرات را commit و به شاخهٔ اصلی ارسال کنید:

```bash
git add .
git commit -m "Prepare release 0.3.0"
git push origin main
```

اکنون یک تگ مطابق شمارهٔ نسخه بسازید و آن را به GitHub ارسال کنید:

```bash
git tag v0.3.0
git push origin v0.3.0
```

پس از ارسال تگ، GitHub Actions به‌صورت خودکار این مراحل را انجام می‌دهد:

1. مخزن را دریافت می‌کند.
2. Python و ابزارهای build را نصب می‌کند.
3. تست‌ها را اجرا می‌کند.
4. فایل wheel و source distribution را می‌سازد.
5. metadata بسته را با Twine بررسی می‌کند.
6. فایل‌ها را به‌عنوان artifact ذخیره می‌کند.
7. artifact را با Trusted Publishing در PyPI منتشر می‌کند.

وضعیت اجرا را از بخش **Actions** مخزن GitHub مشاهده کنید.

پس از موفقیت workflow، کاربران می‌توانند Qcat را نصب کنند:

```bash
python -m pip install qcat
```

برای نصب نسخهٔ مشخص:

```bash
python -m pip install qcat==0.3.0
```

## آزمایش با TestPyPI

TestPyPI یک سرویس جداگانه برای آزمایش انتشار است. حساب کاربری، پروژه و Trusted Publisher آن با PyPI اصلی جدا هستند.

برای استفاده از TestPyPI باید یک publisher جداگانه با environment مثلاً `testpypi` بسازید. تنظیم اصلی action به شکل زیر است:

```yaml
permissions:
  id-token: write

steps:
  - uses: pypa/gh-action-pypi-publish@release/v1
    with:
      repository-url: https://test.pypi.org/legacy/
```

برای آزمایش محلی، وابستگی‌ها را از PyPI اصلی نصب کنید و بستهٔ آزمایشی را بدون نصب وابستگی‌ها از TestPyPI دریافت کنید:

```bash
python -m pip install numpy pandas pygame
python -m pip install \
  --index-url https://test.pypi.org/simple/ \
  --no-deps qcat
```

گزینهٔ `--no-deps` از تلاش pip برای دریافت NumPy، Pandas و Pygame از TestPyPI جلوگیری می‌کند. راهنمای رسمی [Using TestPyPI](https://packaging.python.org/guides/using-testpypi/) جزئیات این روش را توضیح می‌دهد.

## انتشار دستی با Twine

اگر به GitHub Actions دسترسی ندارید، می‌توانید به‌صورت دستی از API token استفاده کنید:

```bash
python -m pip install --upgrade build twine
rm -rf build dist src/*.egg-info
python -m build
python -m twine check dist/*
python -m twine upload dist/*
```

در روش دستی، نام کاربری `__token__` و مقدار API token شامل پیشوند `pypi-` است. توکن را داخل repository، README، کد برنامه یا commit ذخیره نکنید.

برای انتشار خودکار GitHub Actions، Trusted Publishing روش پیشنهادی است؛ زیرا توکن دائمی در Secrets پروژه ذخیره نمی‌شود.
