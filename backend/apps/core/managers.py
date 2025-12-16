from django.db import models
from django.db.models import Q, Count, Case, When
from .context import get_current_organization


class OrganizationManager(models.Manager):
    def active(self):
        return self.filter(is_active=True)


class OrganizationScopedManager(models.Manager):
    def get_queryset(self):
        qs = super().get_queryset()
        org = get_current_organization()
        if org:
            return qs.filter(organization=org)
        return qs

    def all_organizations(self):
        return super().get_queryset()


class ProjectManager(OrganizationScopedManager):
    def active(self):
        return self.filter(status="ACTIVE")

    def with_task_stats(self):
        return self.annotate(
            total_tasks=Count("tasks"),
            completed_tasks=Count(
                Case(
                    When(tasks__status="DONE", then=1),
                    output_field=models.IntegerField(),
                )
            ),
        )

    def search(self, query):
        return self.filter(Q(name__icontains=query) | Q(description__icontains=query))


class TaskManager(OrganizationScopedManager):
    def get_queryset(self):
        qs = super(OrganizationScopedManager, self).get_queryset()
        org = get_current_organization()
        if org:
            return qs.filter(project__organization=org)
        return qs

    def todo(self):
        return self.filter(status="TODO")

    def in_progress(self):
        return self.filter(status="IN_PROGRESS")

    def done(self):
        return self.filter(status="DONE")

    def assigned_to(self, email):
        return self.filter(assignee_email=email)

    def overdue(self):
        from django.utils import timezone

        return self.filter(
            due_date__lt=timezone.now(), status__in=["TODO", "IN_PROGRESS"]
        )

    def with_comment_count(self):
        return self.annotate(comment_count=Count("comments"))

    def search(self, query):
        return self.filter(
            Q(title__icontains=query)
            | Q(description__icontains=query)
            | Q(assignee_email__icontains=query)
        )
