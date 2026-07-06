import os
from importlib import import_module

from django.core.asgi import get_asgi_application  # type: ignore

try:
    ProtocolTypeRouter = import_module("channels.routing").ProtocolTypeRouter
except ImportError as exc:  # pragma: no cover
    raise RuntimeError(
        "The 'channels' package is required to run the ASGI application."
    ) from exc

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django_asgi_app = get_asgi_application()

application = ProtocolTypeRouter({
    'http': django_asgi_app,
})