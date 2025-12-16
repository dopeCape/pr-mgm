import graphene
from apps.core.models import Organization
from apps.api.types import OrganizationType
from apps.core.context import get_current_organization


class OrganizationQuery(graphene.ObjectType):
    organization = graphene.Field(OrganizationType, slug=graphene.String())

    organizations = graphene.List(OrganizationType, is_active=graphene.Boolean())

    current_organization = graphene.Field(OrganizationType)

    def resolve_organization(self, info, slug=None):
        if slug:
            return Organization.objects.filter(slug=slug).first()
        return get_current_organization()

    def resolve_organizations(self, info, is_active=None):
        qs = Organization.objects.all()
        if is_active is not None:
            qs = qs.filter(is_active=is_active)
        return qs

    def resolve_current_organization(self, info):
        return get_current_organization()
