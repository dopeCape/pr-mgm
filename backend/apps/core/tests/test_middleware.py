import pytest
from django.test import RequestFactory
from apps.core.middleware import OrganizationMiddleware
from apps.core.context import get_current_organization
from apps.core.exceptions import (
    OrganizationNotFoundError,
    MissingOrganizationHeaderError,
)
from .factories import OrganizationFactory


@pytest.mark.django_db
class TestOrganizationMiddleware:
    def test_middleware_sets_organization_context(self, request_factory):
        org = OrganizationFactory()

        def get_response(request):
            return None

        middleware = OrganizationMiddleware(get_response)

        request = request_factory.get("/graphql")
        request.headers = {"X-Organization-Slug": org.slug}

        try:
            middleware(request)
        except:
            pass

        assert get_current_organization() == org

    def test_middleware_handles_missing_header(self, request_factory):
        def get_response(request):
            return None

        middleware = OrganizationMiddleware(get_response)

        request = request_factory.post("/graphql")
        request.headers = {}

        with pytest.raises(MissingOrganizationHeaderError):
            middleware(request)

    def test_middleware_handles_invalid_slug(self, request_factory):
        def get_response(request):
            return None

        middleware = OrganizationMiddleware(get_response)

        request = request_factory.get("/graphql")
        request.headers = {"X-Organization-Slug": "invalid-slug"}

        with pytest.raises(OrganizationNotFoundError):
            middleware(request)

    def test_middleware_clears_context_after_request(
        self, request_factory, organization
    ):
        def get_response(request):
            class MockResponse:
                pass

            return MockResponse()

        middleware = OrganizationMiddleware(get_response)

        request = request_factory.get("/test")
        request.headers = {"X-Organization-Slug": organization.slug}

        middleware(request)

        assert get_current_organization() is None
