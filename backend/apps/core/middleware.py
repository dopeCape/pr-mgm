from .context import set_current_organization, clear_current_organization
from .models import Organization
from .exceptions import OrganizationNotFoundError, MissingOrganizationHeaderError


class OrganizationMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        org_slug = request.headers.get("X-Organization-Slug")

        if org_slug:
            try:
                org = Organization.objects.get(slug=org_slug, is_active=True)
                set_current_organization(org)
            except Organization.DoesNotExist:
                clear_current_organization()
                raise OrganizationNotFoundError(f"Organization '{org_slug}' not found")
        else:
            clear_current_organization()
            if request.path.startswith("/graphql") and request.method == "POST":
                raise MissingOrganizationHeaderError(
                    "X-Organization-Slug header is required"
                )

        response = self.get_response(request)
        clear_current_organization()
        return response
