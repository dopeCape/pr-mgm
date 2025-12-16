from .context import get_current_organization
from .exceptions import PermissionDeniedError


def check_organization_access(obj):
    current_org = get_current_organization()
    if not current_org:
        raise PermissionDeniedError("No organization context set")

    if hasattr(obj, "organization"):
        if obj.organization != current_org:
            raise PermissionDeniedError("Access denied to this resource")
    elif hasattr(obj, "project"):
        if obj.project.organization != current_org:
            raise PermissionDeniedError("Access denied to this resource")

    return True


def can_create_project(organization):
    current_org = get_current_organization()
    if not current_org:
        return False
    return organization == current_org


def can_modify_project(project):
    current_org = get_current_organization()
    if not current_org:
        return False
    return project.organization == current_org


def can_create_task(project):
    return can_modify_project(project)


def can_modify_task(task):
    current_org = get_current_organization()
    if not current_org:
        return False
    return task.project.organization == current_org


def can_add_comment(task):
    return can_modify_task(task)
