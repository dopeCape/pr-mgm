import json
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
from apps.core.models import Organization


class UpdatesConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.organization_slug = self.scope["url_route"]["kwargs"].get(
            "organization_slug"
        )

        if not self.organization_slug:
            await self.close()
            return

        org_exists = await self.check_organization_exists(self.organization_slug)
        if not org_exists:
            await self.close()
            return

        self.room_group_name = f"org_{self.organization_slug}"

        await self.channel_layer.group_add(self.room_group_name, self.channel_name)

        await self.accept()

        await self.send(
            text_data=json.dumps(
                {
                    "type": "connection.established",
                    "organization_slug": self.organization_slug,
                }
            )
        )

    async def disconnect(self, close_code):
        if hasattr(self, "room_group_name"):
            await self.channel_layer.group_discard(
                self.room_group_name, self.channel_name
            )

    async def receive(self, text_data):
        try:
            data = json.loads(text_data)
            message_type = data.get("type")

            if message_type == "ping":
                await self.send(text_data=json.dumps({"type": "pong"}))
        except json.JSONDecodeError:
            pass

    async def broadcast_update(self, event):
        await self.send(
            text_data=json.dumps(
                {"event_type": event["event_type"], "data": event["data"]}
            )
        )

    @database_sync_to_async
    def check_organization_exists(self, slug):
        return Organization.objects.filter(slug=slug, is_active=True).exists()


class ProjectUpdatesConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.organization_slug = self.scope["url_route"]["kwargs"].get(
            "organization_slug"
        )
        self.project_id = self.scope["url_route"]["kwargs"].get("project_id")

        if not self.organization_slug:
            await self.close()
            return

        self.room_group_name = f"org_{self.organization_slug}_project_{self.project_id}"

        await self.channel_layer.group_add(self.room_group_name, self.channel_name)

        await self.accept()

    async def disconnect(self, close_code):
        if hasattr(self, "room_group_name"):
            await self.channel_layer.group_discard(
                self.room_group_name, self.channel_name
            )

    async def receive(self, text_data):
        try:
            data = json.loads(text_data)
            message_type = data.get("type")

            if message_type == "ping":
                await self.send(text_data=json.dumps({"type": "pong"}))
        except json.JSONDecodeError:
            pass

    async def project_update(self, event):
        await self.send(
            text_data=json.dumps(
                {"event_type": event["event_type"], "data": event["data"]}
            )
        )


class TaskUpdatesConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.organization_slug = self.scope["url_route"]["kwargs"].get(
            "organization_slug"
        )
        self.task_id = self.scope["url_route"]["kwargs"].get("task_id")

        if not self.organization_slug:
            await self.close()
            return

        self.room_group_name = f"org_{self.organization_slug}_task_{self.task_id}"

        await self.channel_layer.group_add(self.room_group_name, self.channel_name)

        await self.accept()

    async def disconnect(self, close_code):
        if hasattr(self, "room_group_name"):
            await self.channel_layer.group_discard(
                self.room_group_name, self.channel_name
            )

    async def receive(self, text_data):
        try:
            data = json.loads(text_data)
            message_type = data.get("type")

            if message_type == "ping":
                await self.send(text_data=json.dumps({"type": "pong"}))
        except json.JSONDecodeError:
            pass

    async def task_update(self, event):
        await self.send(
            text_data=json.dumps(
                {"event_type": event["event_type"], "data": event["data"]}
            )
        )
