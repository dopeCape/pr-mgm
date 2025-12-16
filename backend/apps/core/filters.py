import django_filters
from django.db.models import Q
from .models import Project, Task, TaskComment
from .constants import ProjectStatus, TaskStatus


class ProjectFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(lookup_expr="icontains")
    status = django_filters.MultipleChoiceFilter(choices=ProjectStatus.choices)
    created_after = django_filters.DateTimeFilter(
        field_name="created_at", lookup_expr="gte"
    )
    created_before = django_filters.DateTimeFilter(
        field_name="created_at", lookup_expr="lte"
    )
    due_after = django_filters.DateFilter(field_name="due_date", lookup_expr="gte")
    due_before = django_filters.DateFilter(field_name="due_date", lookup_expr="lte")
    search = django_filters.CharFilter(method="search_filter")

    class Meta:
        model = Project
        fields = ["status", "name"]

    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(name__icontains=value) | Q(description__icontains=value)
        )


class TaskFilter(django_filters.FilterSet):
    title = django_filters.CharFilter(lookup_expr="icontains")
    status = django_filters.MultipleChoiceFilter(choices=TaskStatus.choices)
    assignee_email = django_filters.CharFilter(lookup_expr="iexact")
    project_id = django_filters.NumberFilter(field_name="project__id")
    priority = django_filters.NumberFilter()
    priority_gte = django_filters.NumberFilter(field_name="priority", lookup_expr="gte")
    priority_lte = django_filters.NumberFilter(field_name="priority", lookup_expr="lte")
    created_after = django_filters.DateTimeFilter(
        field_name="created_at", lookup_expr="gte"
    )
    created_before = django_filters.DateTimeFilter(
        field_name="created_at", lookup_expr="lte"
    )
    due_after = django_filters.DateTimeFilter(field_name="due_date", lookup_expr="gte")
    due_before = django_filters.DateTimeFilter(field_name="due_date", lookup_expr="lte")
    search = django_filters.CharFilter(method="search_filter")

    class Meta:
        model = Task
        fields = ["status", "assignee_email", "priority"]

    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(title__icontains=value)
            | Q(description__icontains=value)
            | Q(assignee_email__icontains=value)
        )


class TaskCommentFilter(django_filters.FilterSet):
    task_id = django_filters.NumberFilter(field_name="task__id")
    author_email = django_filters.CharFilter(lookup_expr="iexact")
    created_after = django_filters.DateTimeFilter(
        field_name="created_at", lookup_expr="gte"
    )
    created_before = django_filters.DateTimeFilter(
        field_name="created_at", lookup_expr="lte"
    )
    search = django_filters.CharFilter(method="search_filter")

    class Meta:
        model = TaskComment
        fields = ["task_id", "author_email"]

    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(content__icontains=value) | Q(author_email__icontains=value)
        )
