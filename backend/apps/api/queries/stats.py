import graphene
from django.db.models import Count, Q
from apps.core.models import Project, Task
from apps.api.decorators import organization_required


class ProjectStatsType(graphene.ObjectType):
    total_projects = graphene.Int()
    active_projects = graphene.Int()
    completed_projects = graphene.Int()
    on_hold_projects = graphene.Int()


class TaskStatsType(graphene.ObjectType):
    total_tasks = graphene.Int()
    todo_tasks = graphene.Int()
    in_progress_tasks = graphene.Int()
    done_tasks = graphene.Int()
    blocked_tasks = graphene.Int()
    overdue_tasks = graphene.Int()


class OrganizationStatsType(graphene.ObjectType):
    project_stats = graphene.Field(ProjectStatsType)
    task_stats = graphene.Field(TaskStatsType)
    completion_rate = graphene.Float()


class StatsQuery(graphene.ObjectType):
    organization_stats = graphene.Field(OrganizationStatsType)

    project_stats = graphene.Field(ProjectStatsType)

    task_stats = graphene.Field(TaskStatsType)

    @organization_required
    def resolve_organization_stats(self, info):
        project_stats = self.resolve_project_stats(info)
        task_stats = self.resolve_task_stats(info)

        total_tasks = task_stats.total_tasks
        completed_tasks = task_stats.done_tasks
        completion_rate = (
            (completed_tasks / total_tasks * 100) if total_tasks > 0 else 0
        )

        return OrganizationStatsType(
            project_stats=project_stats,
            task_stats=task_stats,
            completion_rate=completion_rate,
        )

    @organization_required
    def resolve_project_stats(self, info):
        projects = Project.objects.all()

        stats = projects.aggregate(
            total=Count("id"),
            active=Count("id", filter=Q(status="ACTIVE")),
            completed=Count("id", filter=Q(status="COMPLETED")),
            on_hold=Count("id", filter=Q(status="ON_HOLD")),
        )

        return ProjectStatsType(
            total_projects=stats["total"],
            active_projects=stats["active"],
            completed_projects=stats["completed"],
            on_hold_projects=stats["on_hold"],
        )

    @organization_required
    def resolve_task_stats(self, info):
        from django.utils import timezone

        tasks = Task.objects.all()

        stats = tasks.aggregate(
            total=Count("id"),
            todo=Count("id", filter=Q(status="TODO")),
            in_progress=Count("id", filter=Q(status="IN_PROGRESS")),
            done=Count("id", filter=Q(status="DONE")),
            blocked=Count("id", filter=Q(status="BLOCKED")),
        )

        overdue = tasks.filter(
            due_date__lt=timezone.now(), status__in=["TODO", "IN_PROGRESS"]
        ).count()

        return TaskStatsType(
            total_tasks=stats["total"],
            todo_tasks=stats["todo"],
            in_progress_tasks=stats["in_progress"],
            done_tasks=stats["done"],
            blocked_tasks=stats["blocked"],
            overdue_tasks=overdue,
        )
