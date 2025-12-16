import graphene
from apps.core.constants import ProjectStatus


class CreateProjectInput(graphene.InputObjectType):
    name = graphene.String(required=True)
    description = graphene.String()
    status = graphene.String(default_value=ProjectStatus.ACTIVE)
    due_date = graphene.Date()


class UpdateProjectInput(graphene.InputObjectType):
    id = graphene.ID(required=True)
    name = graphene.String()
    description = graphene.String()
    status = graphene.String()
    due_date = graphene.Date()


class ProjectFilterInput(graphene.InputObjectType):
    name = graphene.String()
    status = graphene.List(graphene.String)
    created_after = graphene.DateTime()
    created_before = graphene.DateTime()
    due_after = graphene.Date()
    due_before = graphene.Date()
    search = graphene.String()


class ProjectOrderInput(graphene.InputObjectType):
    field = graphene.String(required=True)
    direction = graphene.String(default_value="ASC")
