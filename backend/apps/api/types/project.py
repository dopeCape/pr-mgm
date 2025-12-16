import graphene
from graphene_django import DjangoObjectType
from apps.core.models import Project


class ProjectStatsType(graphene.ObjectType):
    total_tasks = graphene.Int()
    completed_tasks = graphene.Int()
    in_progress_tasks = graphene.Int()
    todo_tasks = graphene.Int()
    completion_rate = graphene.Float()


class ProjectType(DjangoObjectType):
    task_count = graphene.Int()
    completed_tasks_count = graphene.Int()
    completion_rate = graphene.Float()
    stats = graphene.Field(ProjectStatsType)

    class Meta:
        model = Project
        fields = [
            "id",
            "organization",
            "name",
            "description",
            "status",
            "due_date",
            "created_at",
            "updated_at",
        ]

    def resolve_task_count(self, info):
        return self.task_count

    def resolve_completed_tasks_count(self, info):
        return self.completed_tasks_count

    def resolve_completion_rate(self, info):
        return self.completion_rate

    def resolve_stats(self, info):
        tasks = self.tasks.all()
        total = tasks.count()
        completed = tasks.filter(status="DONE").count()
        in_progress = tasks.filter(status="IN_PROGRESS").count()
        todo = tasks.filter(status="TODO").count()

        return ProjectStatsType(
            total_tasks=total,
            completed_tasks=completed,
            in_progress_tasks=in_progress,
            todo_tasks=todo,
            completion_rate=self.completion_rate,
        )
