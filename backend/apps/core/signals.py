from django.db.models.signals import post_save, post_delete, pre_save
from django.dispatch import receiver
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync
from .models import Project, Task, TaskComment
from .constants import EventType


def broadcast_event(event_type, data, organization_slug):
    channel_layer = get_channel_layer()
    group_name = f"org_{organization_slug}"

    async_to_sync(channel_layer.group_send)(
        group_name, {"type": "broadcast_update", "event_type": event_type, "data": data}
    )


@receiver(post_save, sender=Project)
def project_saved(sender, instance, created, **kwargs):
    event_type = EventType.PROJECT_CREATED if created else EventType.PROJECT_UPDATED
    data = {
        "id": str(instance.id),
        "name": instance.name,
        "status": instance.status,
        "organization_slug": instance.organization.slug,
    }
    broadcast_event(event_type, data, instance.organization.slug)


@receiver(post_delete, sender=Project)
def project_deleted(sender, instance, **kwargs):
    data = {"id": str(instance.id), "organization_slug": instance.organization.slug}
    broadcast_event(EventType.PROJECT_DELETED, data, instance.organization.slug)


@receiver(post_save, sender=Task)
def task_saved(sender, instance, created, **kwargs):
    event_type = EventType.TASK_CREATED if created else EventType.TASK_UPDATED
    data = {
        "id": str(instance.id),
        "title": instance.title,
        "status": instance.status,
        "project_id": str(instance.project.id),
        "organization_slug": instance.project.organization.slug,
    }
    broadcast_event(event_type, data, instance.project.organization.slug)


@receiver(post_delete, sender=Task)
def task_deleted(sender, instance, **kwargs):
    data = {
        "id": str(instance.id),
        "project_id": str(instance.project.id),
        "organization_slug": instance.project.organization.slug,
    }
    broadcast_event(EventType.TASK_DELETED, data, instance.project.organization.slug)


@receiver(post_save, sender=TaskComment)
def comment_saved(sender, instance, created, **kwargs):
    event_type = EventType.COMMENT_CREATED if created else EventType.COMMENT_UPDATED
    data = {
        "id": str(instance.id),
        "content": instance.content,
        "task_id": str(instance.task.id),
        "author_email": instance.author_email,
        "organization_slug": instance.task.project.organization.slug,
    }
    broadcast_event(event_type, data, instance.task.project.organization.slug)


@receiver(post_delete, sender=TaskComment)
def comment_deleted(sender, instance, **kwargs):
    data = {
        "id": str(instance.id),
        "task_id": str(instance.task.id),
        "organization_slug": instance.task.project.organization.slug,
    }
    broadcast_event(
        EventType.COMMENT_DELETED, data, instance.task.project.organization.slug
    )
