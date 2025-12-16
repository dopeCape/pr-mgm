import pytest
from apps.core.permissions import (
    check_organization_access,
    can_create_project,
    can_modify_project,
    can_create_task,
    can_modify_task,
    can_add_comment,
)
from apps.core.context import set_current_organization, clear_current_organization
from apps.core.exceptions import PermissionDeniedError
from .factories import OrganizationFactory, ProjectFactory, TaskFactory


@pytest.mark.django_db
class TestPermissions:
    def test_check_organization_access_allowed(self, organization, project):
        set_current_organization(organization)
        assert check_organization_access(project) is True
        clear_current_organization()

    def test_check_organization_access_denied(self, project):
        other_org = OrganizationFactory()
        set_current_organization(other_org)

        with pytest.raises(PermissionDeniedError):
            check_organization_access(project)

        clear_current_organization()

    def test_can_create_project_allowed(self, organization):
        set_current_organization(organization)
        assert can_create_project(organization) is True
        clear_current_organization()

    def test_can_create_project_denied(self, organization):
        other_org = OrganizationFactory()
        set_current_organization(other_org)
        assert can_create_project(organization) is False
        clear_current_organization()

    def test_can_modify_project_allowed(self, organization, project):
        set_current_organization(organization)
        assert can_modify_project(project) is True
        clear_current_organization()

    def test_can_modify_project_denied(self, project):
        other_org = OrganizationFactory()
        set_current_organization(other_org)
        assert can_modify_project(project) is False
        clear_current_organization()

    def test_can_create_task_allowed(self, organization, project):
        set_current_organization(organization)
        assert can_create_task(project) is True
        clear_current_organization()

    def test_can_modify_task_allowed(self, organization, task):
        set_current_organization(organization)
        assert can_modify_task(task) is True
        clear_current_organization()

    def test_can_add_comment_allowed(self, organization, task):
        set_current_organization(organization)
        assert can_add_comment(task) is True
        clear_current_organization()
