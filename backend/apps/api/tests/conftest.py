import pytest
from graphene.test import Client
from apps.api.schema import schema
from apps.core.context import set_current_organization, clear_current_organization


@pytest.fixture
def graphql_client():
    return Client(schema)


@pytest.fixture
def organization(db):
    from apps.core.tests.factories import OrganizationFactory

    return OrganizationFactory()


@pytest.fixture
def project(db, organization):
    from apps.core.tests.factories import ProjectFactory

    return ProjectFactory(organization=organization)


@pytest.fixture
def task(db, project):
    from apps.core.tests.factories import TaskFactory

    return TaskFactory(project=project)


@pytest.fixture
def comment(db, task):
    from apps.core.tests.factories import TaskCommentFactory

    return TaskCommentFactory(task=task)


@pytest.fixture(autouse=True)
def setup_organization_context(organization):
    set_current_organization(organization)
    yield
    clear_current_organization()
