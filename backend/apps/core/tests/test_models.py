import pytest
from django.core.exceptions import ValidationError
from apps.core.models import Organization, Project, Task, TaskComment
from apps.core.constants import ProjectStatus, TaskStatus
from .factories import (
    OrganizationFactory,
    ProjectFactory,
    TaskFactory,
    TaskCommentFactory,
)


@pytest.mark.django_db
class TestOrganization:
    def test_create_organization(self):
        org = OrganizationFactory()
        assert org.id is not None
        assert org.name
        assert org.slug
        assert org.is_active is True

    def test_organization_slug_auto_generation(self):
        org = Organization.objects.create(
            name="Test Company", contact_email="test@example.com"
        )
        assert org.slug == "test-company"

    def test_organization_string_representation(self):
        org = OrganizationFactory(name="Acme Corp")
        assert str(org) == "Acme Corp"


@pytest.mark.django_db
class TestProject:
    def test_create_project(self, organization):
        project = ProjectFactory(organization=organization)
        assert project.id is not None
        assert project.organization == organization
        assert project.status == ProjectStatus.ACTIVE

    def test_project_task_count(self, project):
        TaskFactory.create_batch(3, project=project)
        assert project.task_count == 3

    def test_project_completed_tasks_count(self, project):
        TaskFactory.create_batch(2, project=project, status=TaskStatus.DONE)
        TaskFactory.create_batch(3, project=project, status=TaskStatus.TODO)
        assert project.completed_tasks_count == 2

    def test_project_completion_rate(self, project):
        TaskFactory.create_batch(5, project=project, status=TaskStatus.DONE)
        TaskFactory.create_batch(5, project=project, status=TaskStatus.TODO)
        assert project.completion_rate == 50.0

    def test_project_completion_rate_no_tasks(self, project):
        assert project.completion_rate == 0.0

    def test_project_cascade_delete(self, project):
        task = TaskFactory(project=project)
        project_id = project.id
        project.delete()
        assert not Task.objects.filter(id=task.id).exists()


@pytest.mark.django_db
class TestTask:
    def test_create_task(self, project):
        task = TaskFactory(project=project)
        assert task.id is not None
        assert task.project == project
        assert task.status == TaskStatus.TODO

    def test_task_comment_count(self, task):
        TaskCommentFactory.create_batch(4, task=task)
        assert task.comment_count == 4

    def test_task_string_representation(self, task):
        task.title = "Test Task"
        assert str(task) == "Test Task"

    def test_task_priority_default(self, project):
        task = TaskFactory(project=project)
        assert task.priority == 0


@pytest.mark.django_db
class TestTaskComment:
    def test_create_comment(self, task):
        comment = TaskCommentFactory(task=task)
        assert comment.id is not None
        assert comment.task == task

    def test_comment_string_representation(self, task):
        task.title = "My Task"
        comment = TaskCommentFactory(task=task, author_email="test@example.com")
        assert "My Task" in str(comment)
        assert "test@example.com" in str(comment)

    def test_comment_cascade_delete(self, task):
        comment = TaskCommentFactory(task=task)
        comment_id = comment.id
        task.delete()
        assert not TaskComment.objects.filter(id=comment_id).exists()
