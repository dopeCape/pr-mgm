import graphene
from graphene_subscriptions.events import CREATED, UPDATED, DELETED

from apps.core.constants import EventType
from .types import EventPayload


class Subscription(graphene.ObjectType):
    project_updates = graphene.Field(
        EventPayload, organization_slug=graphene.String(required=True)
    )

    task_updates = graphene.Field(
        EventPayload,
        organization_slug=graphene.String(required=True),
        project_id=graphene.ID(),
    )

    comment_updates = graphene.Field(
        EventPayload,
        organization_slug=graphene.String(required=True),
        task_id=graphene.ID(),
    )

    def resolve_project_updates(root, info, organization_slug):
        return root.filter(
            lambda event: (
                event.get("organization_slug") == organization_slug
                and event.get("event_type", "").startswith("project.")
            )
        )

    def resolve_task_updates(root, info, organization_slug, project_id=None):
        def filter_fn(event):
            matches_org = event.get("organization_slug") == organization_slug
            matches_type = event.get("event_type", "").startswith("task.")

            if project_id:
                matches_project = str(event.get("data", {}).get("project_id")) == str(
                    project_id
                )
                return matches_org and matches_type and matches_project

            return matches_org and matches_type

        return root.filter(filter_fn)

    def resolve_comment_updates(root, info, organization_slug, task_id=None):
        def filter_fn(event):
            matches_org = event.get("organization_slug") == organization_slug
            matches_type = event.get("event_type", "").startswith("comment.")

            if task_id:
                matches_task = str(event.get("data", {}).get("task_id")) == str(task_id)
                return matches_org and matches_type and matches_task

            return matches_org and matches_type

        return root.filter(filter_fn)
