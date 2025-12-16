import graphene
from graphene_django import DjangoObjectType
from apps.core.models import Task


class TaskType(DjangoObjectType):
    comment_count = graphene.Int()
    is_overdue = graphene.Boolean()

    class Meta:
        model = Task
        fields = [
            "id",
            "project",
            "title",
            "description",
            "status",
            "assignee_email",
            "due_date",
            "priority",
            "created_at",
            "updated_at",
        ]

    def resolve_comment_count(self, info):
        return self.comment_count

    def resolve_is_overdue(self, info):
        if not self.due_date:
            return False
        from django.utils import timezone

        return self.due_date < timezone.now() and self.status in ["TODO", "IN_PROGRESS"]
