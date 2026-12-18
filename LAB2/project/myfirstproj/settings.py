import os
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = os.environ["DJANGO_SECRET_KEY"]
DEBUG = False
ALLOWED_HOSTS = ["localhost", "127.0.0.1", "testserver"]
ROOT_URLCONF = "myfirstproj.urls"
INSTALLED_APPS = ["django.contrib." + a for a in (
    "admin","auth","contenttypes","sessions","messages","staticfiles"
)] + ["myapp"]
MIDDLEWARE = [
    "myapp.middleware.RequestLogMiddleware",
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]
TEMPLATES = [dict(BACKEND="django.template.backends.django.DjangoTemplates",
    DIRS=[BASE_DIR / "myapp" / "templates"], APP_DIRS=True,
    OPTIONS={"context_processors":[
        "django.template.context_processors.request",
        "django.contrib.auth.context_processors.auth",
        "django.contrib.messages.context_processors.messages"]})]
DATABASES = {"default":dict(ENGINE="django.db.backends.postgresql",
    NAME="study", USER="userdb", HOST="db", PORT=5432,
    PASSWORD=os.environ["POSTGRES_PASSWORD"])}
STATIC_URL = "static/"
LANGUAGE_CODE = "ru"
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
