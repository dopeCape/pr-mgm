import threading

_thread_locals = threading.local()


def set_current_organization(organization):
    _thread_locals.organization = organization


def get_current_organization():
    return getattr(_thread_locals, "organization", None)


def clear_current_organization():
    if hasattr(_thread_locals, "organization"):
        delattr(_thread_locals, "organization")


def require_organization():
    org = get_current_organization()
    if not org:
        from .exceptions import OrganizationRequiredError

        raise OrganizationRequiredError("Organization context is required")
    return org
