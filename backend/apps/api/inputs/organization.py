import graphene


class CreateOrganizationInput(graphene.InputObjectType):
    name = graphene.String(required=True)
    slug = graphene.String(required=True)
    contact_email = graphene.String(required=True)


class UpdateOrganizationInput(graphene.InputObjectType):
    id = graphene.ID(required=True)
    name = graphene.String()
    contact_email = graphene.String()
    is_active = graphene.Boolean()
