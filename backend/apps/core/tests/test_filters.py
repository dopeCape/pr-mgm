import pytest
from apps.core.filters import ProjectFilter, TaskFilter, TaskCommentFilter
from apps.core.constants import ProjectStatus, TaskStatus
from apps.core.context import set_current_organization, clear_current_organization
from .factories import (
    OrganizationFactory,
    ProjectFactory,
    TaskFactory,
    TaskCommentFactory,
)


@pytest.mark.django_db
class TestProjectFilter:
    def test_filter_by_status(self, organization):
        set_current_organization(organization)

        ProjectFactory.create_batch(
            2, organization=organization, status=ProjectStatus.ACTIVE
        )
        ProjectFactory.create_batch(
            1, organization=organization, status=ProjectStatus.COMPLETED
        )

        from apps.core.models import Project

        filterset = ProjectFilter(
            {"status": [ProjectStatus.ACTIVE]}, queryset=Project.objects.all()
        )
        assert filterset.qs.count() == 2

        clear_current_organization()

    def test_filter_by_name(self, organization):
        set_current_organization(organization)

        ProjectFactory(organization=organization, name="Django Project")
        ProjectFactory(organization=organization, name="React App")

        from apps.core.models import Project

        filterset = ProjectFilter({"name": "Django"}, queryset=Project.objects.all())
        assert filterset.qs.count() == 1

        clear_current_organization()

    def test_search_filter(self, organization):
        set_current_organization(organization)

        ProjectFactory(
            organization=organization, name="Test", description="Django backend"
        )
        ProjectFactory(
            organization=organization, name="Other", description="React frontend"
        )

        from apps.core.models import Project

        filterset = ProjectFilter({"search": "Django"}, queryset=Project.objects.all())
        assert filterset.qs.count() == 1

        clear_current_organization()


@pytest.mark.django_db
class TestTaskFilter:
    def test_filter_by_status(self, organization):
        set_current_organization(organization)

        project = ProjectFactory(organization=organization)
        TaskFactory.create_batch(3, project=project, status=TaskStatus.TODO)
        TaskFactory.create_batch(2, project=project, status=TaskStatus.DONE)

        from apps.core.models import Task

        filterset = TaskFilter(
            {"status": [TaskStatus.TODO]}, queryset=Task.objects.all()
        )
        assert filterset.qs.count() == 3

        clear_current_organization()

    def test_filter_by_assignee(self, organization):
        set_current_organization(organization)

        project = ProjectFactory(organization=organization)
        TaskFactory.create_batch(2, project=project, assignee_email="test@example.com")
        TaskFactory.create_batch(1, project=project, assignee_email="other@example.com")

        from apps.core.models import Task

        filterset = TaskFilter(
            {"assignee_email": "test@example.com"}, queryset=Task.objects.all()
        )
        assert filterset.qs.count() == 2

        clear_current_organization()

    def test_filter_by_priority(self, organization):
        set_current_organization(organization)

        project = ProjectFactory(organization=organization)
        TaskFactory.create_batch(2, project=project, priority=2)
        TaskFactory.create_batch(3, project=project, priority=1)

        from apps.core.models import Task

        filterset = TaskFilter({"priority_gte": 2}, queryset=Task.objects.all())
        assert filterset.qs.count() == 2

        clear_current_organization()
