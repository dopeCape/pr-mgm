from django.urls import re_path
from . import consumers

websocket_urlpatterns = [
    re_path(
        r"ws/updates/(?P<organization_slug>[\w-]+)/$",
        consumers.UpdatesConsumer.as_asgi(),
    ),
    re_path(
        r"ws/projects/(?P<organization_slug>[\w-]+)/(?P<project_id>\d+)/$",
        consumers.ProjectUpdatesConsumer.as_asgi(),
    ),
    re_path(
        r"ws/tasks/(?P<organization_slug>[\w-]+)/(?P<task_id>\d+)/$",
        consumers.TaskUpdatesConsumer.as_asgi(),
    ),
]
