import pytest
from apps.core.models import Organization, Project, Task
from apps.core.constants import ProjectStatus, TaskStatus
from apps.core.context import set_current_organization, clear_current_organization
from .factories import OrganizationFactory, ProjectFactory, TaskFactory


@pytest.mark.django_db
class TestOrganizationManager:
    def test_active_organizations(self):
        OrganizationFactory.create_batch(3, is_active=True)
        OrganizationFactory.create_batch(2, is_active=False)

        active_orgs = Organization.objects.active()
        assert active_orgs.count() == 3


@pytest.mark.django_db
class TestProjectManager:
    def test_organization_scoping(self, organization):
        set_current_organization(organization)

        ProjectFactory.create_batch(3, organization=organization)
        other_org = OrganizationFactory()
        ProjectFactory.create_batch(2, organization=other_org)

        projects = Project.objects.all()
        assert projects.count() == 3

        clear_current_organization()

    def test_active_projects(self, organization):
        set_current_organization(organization)

        ProjectFactory.create_batch(
            2, organization=organization, status=ProjectStatus.ACTIVE
        )
        ProjectFactory.create_batch(
            1, organization=organization, status=ProjectStatus.COMPLETED
        )

        active = Project.objects.active()
        assert active.count() == 2

        clear_current_organization()

    def test_with_task_stats(self, organization):
        set_current_organization(organization)

        project = ProjectFactory(organization=organization)
        TaskFactory.create_batch(5, project=project)

        projects = Project.objects.with_task_stats()
        assert projects.first().total_tasks == 5

        clear_current_organization()

    def test_search(self, organization):
        set_current_organization(organization)

        ProjectFactory(organization=organization, name="Django Project")
        ProjectFactory(organization=organization, name="React App")

        results = Project.objects.search("Django")
        assert results.count() == 1

        clear_current_organization()


@pytest.mark.django_db
class TestTaskManager:
    def test_organization_scoping(self, organization):
        set_current_organization(organization)

        project = ProjectFactory(organization=organization)
        TaskFactory.create_batch(3, project=project)

        other_org = OrganizationFactory()
        other_project = ProjectFactory(organization=other_org)
        TaskFactory.create_batch(2, project=other_project)

        tasks = Task.objects.all()
        assert tasks.count() == 3

        clear_current_organization()

    def test_status_filters(self, organization):
        set_current_organization(organization)

        project = ProjectFactory(organization=organization)
        TaskFactory.create_batch(2, project=project, status=TaskStatus.TODO)
        TaskFactory.create_batch(3, project=project, status=TaskStatus.IN_PROGRESS)
        TaskFactory.create_batch(1, project=project, status=TaskStatus.DONE)

        assert Task.objects.todo().count() == 2
        assert Task.objects.in_progress().count() == 3
        assert Task.objects.done().count() == 1

        clear_current_organization()

    def test_assigned_to(self, organization):
        set_current_organization(organization)

        project = ProjectFactory(organization=organization)
        TaskFactory.create_batch(3, project=project, assignee_email="test@example.com")
        TaskFactory.create_batch(2, project=project, assignee_email="other@example.com")

        tasks = Task.objects.assigned_to("test@example.com")
        assert tasks.count() == 3

        clear_current_organization()

    def test_with_comment_count(self, organization):
        set_current_organization(organization)

        project = ProjectFactory(organization=organization)
        task = TaskFactory(project=project)
        from .factories import TaskCommentFactory

        TaskCommentFactory.create_batch(3, task=task)

        tasks = Task.objects.with_comment_count()
        assert tasks.first().comment_count == 3

        clear_current_organization()
