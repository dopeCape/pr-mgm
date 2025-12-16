import pytest
from django.test import RequestFactory
from apps.core.context import set_current_organization, clear_current_organization


@pytest.fixture
def request_factory():
    return RequestFactory()


@pytest.fixture
def organization(db):
    from .factories import OrganizationFactory

    return OrganizationFactory()


@pytest.fixture
def project(db, organization):
    from .factories import ProjectFactory

    return ProjectFactory(organization=organization)


@pytest.fixture
def task(db, project):
    from .factories import TaskFactory

    return TaskFactory(project=project)


@pytest.fixture
def comment(db, task):
    from .factories import TaskCommentFactory

    return TaskCommentFactory(task=task)


@pytest.fixture(autouse=True)
def setup_organization_context(organization):
    set_current_organization(organization)
    yield
    clear_current_organization()


@pytest.fixture
def multiple_organizations(db):
    from .factories import OrganizationFactory

    return [OrganizationFactory() for _ in range(3)]


@pytest.fixture
def multiple_projects(db, organization):
    from .factories import ProjectFactory

    return [ProjectFactory(organization=organization) for _ in range(5)]


@pytest.fixture
def multiple_tasks(db, project):
    from .factories import TaskFactory

    return [TaskFactory(project=project) for _ in range(10)]
