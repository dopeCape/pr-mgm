from functools import wraps
from apps.core.context import require_organization, get_current_organization
from apps.core.permissions import check_organization_access
from apps.core.exceptions import PermissionDeniedError


def require_org(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        require_organization()
        return func(*args, **kwargs)

    return wrapper


def check_access(get_object_func):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            obj = get_object_func(*args, **kwargs)
            check_organization_access(obj)
            return func(*args, **kwargs)

        return wrapper

    return decorator


def organization_required(func):
    @wraps(func)
    def wrapper(cls, root, info, **kwargs):
        org = get_current_organization()
        if not org:
            raise PermissionDeniedError("Organization context required")
        return func(cls, root, info, **kwargs)

    return wrapper


def validate_organization_access(model_class, id_field="id"):
    def decorator(func):
        @wraps(func)
        def wrapper(cls, root, info, **kwargs):
            obj_id = kwargs.get(id_field)
            if obj_id:
                try:
                    obj = model_class.objects.get(pk=obj_id)
                    check_organization_access(obj)
                except model_class.DoesNotExist:
                    from apps.core.exceptions import ResourceNotFoundError

                    raise ResourceNotFoundError(f"{model_class.__name__} not found")
            return func(cls, root, info, **kwargs)

        return wrapper

    return decorator
