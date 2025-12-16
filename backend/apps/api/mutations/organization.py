import graphene
from apps.core.models import Organization
from apps.api.types import OrganizationType
from apps.api.inputs.organization import (
    CreateOrganizationInput,
    UpdateOrganizationInput,
)
from apps.core.validators import validate_organization_slug


class CreateOrganization(graphene.Mutation):
    class Arguments:
        input = CreateOrganizationInput(required=True)

    organization = graphene.Field(OrganizationType)
    success = graphene.Boolean()
    errors = graphene.List(graphene.String)

    def mutate(self, info, input):
        try:
            validate_organization_slug(input.slug)

            organization = Organization.objects.create(
                name=input.name, slug=input.slug, contact_email=input.contact_email
            )

            return CreateOrganization(
                organization=organization, success=True, errors=[]
            )
        except Exception as e:
            return CreateOrganization(organization=None, success=False, errors=[str(e)])


class UpdateOrganization(graphene.Mutation):
    class Arguments:
        input = UpdateOrganizationInput(required=True)

    organization = graphene.Field(OrganizationType)
    success = graphene.Boolean()
    errors = graphene.List(graphene.String)

    def mutate(self, info, input):
        try:
            organization = Organization.objects.get(pk=input.id)

            if hasattr(input, "name") and input.name:
                organization.name = input.name

            if hasattr(input, "contact_email") and input.contact_email:
                organization.contact_email = input.contact_email

            if hasattr(input, "is_active") and input.is_active is not None:
                organization.is_active = input.is_active

            organization.save()

            return UpdateOrganization(
                organization=organization, success=True, errors=[]
            )
        except Organization.DoesNotExist:
            return UpdateOrganization(
                organization=None, success=False, errors=["Organization not found"]
            )
        except Exception as e:
            return UpdateOrganization(organization=None, success=False, errors=[str(e)])


class OrganizationMutations(graphene.ObjectType):
    create_organization = CreateOrganization.Field()
    update_organization = UpdateOrganization.Field()
