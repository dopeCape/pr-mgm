import graphene
from apps.core.models import Task, TaskComment
from apps.core.filters import TaskFilter, TaskCommentFilter
from apps.api.types import TaskType, TaskCommentType, TaskConnection, CommentConnection
from apps.api.types.pagination import build_connection
from apps.api.inputs.task import TaskFilterInput, TaskOrderInput
from apps.api.decorators import organization_required


class TaskQuery(graphene.ObjectType):
    task = graphene.Field(TaskType, id=graphene.ID(required=True))

    tasks = graphene.List(
        TaskType,
        filter=TaskFilterInput(),
        order_by=TaskOrderInput(),
        limit=graphene.Int(),
        offset=graphene.Int(),
    )

    tasks_connection = graphene.Field(
        TaskConnection,
        filter=TaskFilterInput(),
        order_by=TaskOrderInput(),
        first=graphene.Int(),
        after=graphene.String(),
        last=graphene.Int(),
        before=graphene.String(),
    )

    task_comments = graphene.List(
        TaskCommentType,
        task_id=graphene.ID(required=True),
        limit=graphene.Int(),
        offset=graphene.Int(),
    )

    comments_connection = graphene.Field(
        CommentConnection,
        task_id=graphene.ID(),
        first=graphene.Int(),
        after=graphene.String(),
        last=graphene.Int(),
        before=graphene.String(),
    )

    @organization_required
    def resolve_task(self, info, id):
        try:
            return Task.objects.with_comment_count().get(pk=id)
        except Task.DoesNotExist:
            return None

    @organization_required
    def resolve_tasks(self, info, filter=None, order_by=None, limit=None, offset=None):
        queryset = Task.objects.with_comment_count()

        if filter:
            filterset = TaskFilter(filter, queryset=queryset)
            queryset = filterset.qs

        if order_by:
            field = order_by.get("field", "created_at")
            direction = order_by.get("direction", "ASC")
            order_prefix = "" if direction == "ASC" else "-"
            queryset = queryset.order_by(f"{order_prefix}{field}")

        if offset:
            queryset = queryset[offset:]

        if limit:
            queryset = queryset[:limit]

        return queryset

    @organization_required
    def resolve_tasks_connection(
        self,
        info,
        filter=None,
        order_by=None,
        first=None,
        after=None,
        last=None,
        before=None,
    ):
        queryset = Task.objects.with_comment_count()

        if filter:
            filterset = TaskFilter(filter, queryset=queryset)
            queryset = filterset.qs

        if order_by:
            field = order_by.get("field", "created_at")
            direction = order_by.get("direction", "ASC")
            order_prefix = "" if direction == "ASC" else "-"
            queryset = queryset.order_by(f"{order_prefix}{field}")

        connection_data = build_connection(queryset, first, after, last, before)

        from apps.api.types.pagination import TaskConnection, TaskEdge

        return TaskConnection(
            page_info=connection_data["page_info"],
            edges=[TaskEdge(**edge) for edge in connection_data["edges"]],
            total_count=connection_data["total_count"],
        )

    @organization_required
    def resolve_task_comments(self, info, task_id, limit=None, offset=None):
        queryset = TaskComment.objects.filter(task_id=task_id)

        if offset:
            queryset = queryset[offset:]

        if limit:
            queryset = queryset[:limit]

        return queryset

    @organization_required
    def resolve_comments_connection(
        self, info, task_id=None, first=None, after=None, last=None, before=None
    ):
        queryset = TaskComment.objects.all()

        if task_id:
            queryset = queryset.filter(task_id=task_id)

        connection_data = build_connection(queryset, first, after, last, before)

        from apps.api.types.pagination import CommentConnection, CommentEdge

        return CommentConnection(
            page_info=connection_data["page_info"],
            edges=[CommentEdge(**edge) for edge in connection_data["edges"]],
            total_count=connection_data["total_count"],
        )
