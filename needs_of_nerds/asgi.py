import os

from django.core.asgi import get_asgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "needs_of_nerds.settings")

application = get_asgi_application()
