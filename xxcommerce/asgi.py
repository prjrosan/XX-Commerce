"""
ASGI config for xxcommerce project.

This ASGI configuration supports:
- HTTP (normal Django views)
- WebSockets (Channels)
- Future real-time features (chat, notifications, live cart updates, etc.)

If you add WebSocket routes later, update the 'websocket' routing in `store/routing.py`.
"""

import os
from django.core.asgi import get_asgi_application
from channels.routing import ProtocolTypeRouter, URLRouter
from channels.auth import AuthMiddlewareStack

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "xxcommerce.settings")

# Default Django HTTP application
django_asgi_app = get_asgi_application()

# Import your websocket routes if/when needed
try:
    from store.routing import websocket_urlpatterns
except Exception:
    websocket_urlpatterns = []

# Main ASGI application
application = ProtocolTypeRouter({
    "http": django_asgi_app,  # HTTP requests
    "websocket": AuthMiddlewareStack(
        URLRouter(websocket_urlpatterns)
    ),
})

