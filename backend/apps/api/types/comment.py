from graphene_django import DjangoObjectType
from apps.core.models import TaskComment


class TaskCommentType(DjangoObjectType):
    class Meta:
        model = TaskComment
        fields = ["id", "task", "content", "author_email", "created_at", "updated_at"]
