from channels.db import database_sync_to_async
from django.contrib.auth.models import AnonymousUser
from apps.core.models import Organization


class OrganizationWebSocketMiddleware:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        scope["organization"] = None

        headers = dict(scope.get("headers", []))
        org_slug = headers.get(b"x-organization-slug", b"").decode()

        if org_slug:
            org = await self.get_organization(org_slug)
            scope["organization"] = org

        return await self.app(scope, receive, send)

    @database_sync_to_async
    def get_organization(self, slug):
        try:
            return Organization.objects.get(slug=slug, is_active=True)
        except Organization.DoesNotExist:
            return None
