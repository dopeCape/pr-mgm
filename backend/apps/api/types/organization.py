import graphene
from graphene_django import DjangoObjectType
from apps.core.models import Organization


class OrganizationType(DjangoObjectType):
    project_count = graphene.Int()

    class Meta:
        model = Organization
        fields = [
            "id",
            "name",
            "slug",
            "contact_email",
            "created_at",
            "updated_at",
            "is_active",
        ]

    def resolve_project_count(self, info):
        return self.projects.count()
