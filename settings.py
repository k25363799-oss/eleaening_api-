from pathlib import Path
import secrets

BASE_DIR = Path(__file__).resolve().parent.parent


def rahasia(nama):
    """Buat kunci acak sekali, lalu simpan di file."""
    berkas = BASE_DIR / nama
    if not berkas.exists():
        berkas.write_text(secrets.token_urlsafe(32))
    return berkas.read_text().strip()


SECRET_KEY = rahasia("secret.txt")
DEBUG = False
ALLOWED_HOSTS = ["localhost", "127.0.0.1", ".pythonanywhere.com"]
INSTALLED_APPS = ["api"]
MIDDLEWARE = ["django.middleware.common.CommonMiddleware"]
ROOT_URLCONF = "config.urls"
WSGI_APPLICATION = "config.wsgi.application"
DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": BASE_DIR / "db.sqlite3"}}
DEFAULT_AUTO_FIELD = "django.db.models.AutoField"
LANGUAGE_CODE = "id"
TIME_ZONE = "Asia/Makassar"
USE_TZ = True
