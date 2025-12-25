import os
from django.core.asgi import get_asgi_application
from channels.routing import ProtocolTypeRouter, URLRouter
from django.urls import path
from board_app.consumers import ChikiConsumer

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'chikichiki_root.settings')

application = ProtocolTypeRouter({
    "http": get_asgi_application(),
    "websocket": URLRouter([
        path("ws/chiki/<int:maath_id>/", ChikiConsumer.as_view()),
    ]),
})
