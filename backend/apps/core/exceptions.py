class ProjectManagementException(Exception):
    pass


class OrganizationNotFoundError(ProjectManagementException):
    pass


class MissingOrganizationHeaderError(ProjectManagementException):
    pass


class OrganizationRequiredError(ProjectManagementException):
    pass


class PermissionDeniedError(ProjectManagementException):
    pass


class ValidationError(ProjectManagementException):
    pass


class ResourceNotFoundError(ProjectManagementException):
    pass
