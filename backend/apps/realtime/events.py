From channels.layers import get_channel_layer
from asgiref.sync import async_to_sync
from apps.core.constants import EventType


class EventBroadcaster:
    def __init__(self):
        self.channel_layer = get_channel_layer()

    def broadcast_to_organization(self, organization_slug, event_type, data):
        group_name = f'org_{organization_slug}'
        async_to_sync(self.channel_layer.group_send)(
            group_name,
            {
                'type': 'broadcast_update',
                'event_type': event_type,
                'data': data
            }
        )

    def broadcast_project_update(self, organization_slug, project_id, event_type, data):
        group_name = f'org_{organization_slug}_project_{project_id}'
        async_to_sync(self.channel_layer.group_send)(
            group_name,
            {
                'type': 'project_update',
                'event_type': event_type,
                'data': data
            }
        )

    def broadcast_task_update(self, organization_slug, task_id, event_type, data):
        group_name = f'org_{organization_slug}_task_{task_id}'
        async_to_sync(self.channel_layer.group_send)(
            group_name,
            {
                'type': 'task_update',
                'event_type': event_type,
                'data': data
            }
        )

    def notify_project_created(self, project):
        data = {
            'id': str(project.id),
            'name': project.name,
            'status': project.status,
        }
        self.broadcast_to_organization(
            project.organization.slug,
            EventType.PROJECT_CREATED,
            data
        )

    def notify_project_updated(self, project):
        data = {
            'id': str(project.id),
            'name': project.name,
            'status': project.status,
        }
        self.broadcast_to_organization(
            project.organization.slug,
            EventType.PROJECT_UPDATED,
            data
        )
        self.broadcast_project_update(
            project.organization.slug,
            project.id,
            EventType.PROJECT_UPDATED,
            data
        )

    def notify_project_deleted(self, project_id, organization_slug):
        data = {'id': str(project_id)}
        self.broadcast_to_organization(
            organization_slug,
            EventType.PROJECT_DELETED,
            data
        )

    def notify_task_created(self, task):
        data = {
            'id': str(task.id),
            'title': task.title,
            'status': task.status,
            'project_id': str(task.project.id),
        }
        self.broadcast_to_organization(
            task.project.organization.slug,
            EventType.TASK_CREATED,
            data
        )
        self.broadcast_project_update(
            task.project.organization.slug,
            task.project.id,
            EventType.TASK_CREATED,
            data
        )

    def notify_task_updated(self, task):
        data = {
            'id': str(task.id),
            'title': task.title,
            'status': task.status,
            'project_id': str(task.project.id),
        }
        self.broadcast_to_organization(
            task.project.organization.slug,
            EventType.TASK_UPDATED,
            data
        )
        self.broadcast_project_update(
            task.project.organization.slug,
            task.project.id,
            EventType.TASK_UPDATED,
            data
        )
        self.broadcast_task_update(
            task.project.organization.slug,
            task.id,
            EventType.TASK_UPDATED,
            data
        )

    def notify_task_deleted(self, task_id, project_id, organization_slug):
        data = {
            'id': str(task_id),
            'project_id': str(project_id),
        }
        self.broadcast_to_organization(
            organization_slug,
            EventType.TASK_DELETED,
            data
        )

    def notify_comment_created(self, comment):
        data = {
            'id': str(comment.id),
            'content': comment.content,
            'task_id': str(comment.task.id),
            'author_email': comment.author_email,
        }
        self.broadcast_to_organization(
            comment.task.project.organization.slug,
            EventType.COMMENT_CREATED,
            data
        )
        self.broadcast_task_update(
            comment.task.project.organization.slug,
            comment.task.id,
            EventType.COMMENT_CREATED,
            data
        )


broadcaster = EventBroadcaster()

