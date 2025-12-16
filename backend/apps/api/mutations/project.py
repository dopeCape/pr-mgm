import graphene
from apps.core.models import Project
from apps.core.context import require_organization
from apps.core.permissions import can_modify_project
from apps.api.types import ProjectType
from apps.api.inputs.project import CreateProjectInput, UpdateProjectInput
from apps.core.validators import validate_project_name
from apps.api.decorators import organization_required


class CreateProject(graphene.Mutation):
    class Arguments:
        input = CreateProjectInput(required=True)

    project = graphene.Field(ProjectType)
    success = graphene.Boolean()
    errors = graphene.List(graphene.String)

    @staticmethod
    @organization_required
    def mutate(root, info, input):
        try:
            org = require_organization()
            validate_project_name(input.name)

            project = Project.objects.create(
                organization=org,
                name=input.name,
                description=input.get("description", ""),
                status=input.get("status", "ACTIVE"),
                due_date=input.get("due_date"),
            )

            return CreateProject(project=project, success=True, errors=[])
        except Exception as e:
            return CreateProject(project=None, success=False, errors=[str(e)])


class UpdateProject(graphene.Mutation):
    class Arguments:
        input = UpdateProjectInput(required=True)

    project = graphene.Field(ProjectType)
    success = graphene.Boolean()
    errors = graphene.List(graphene.String)

    @staticmethod
    @organization_required
    def mutate(root, info, input):
        try:
            project = Project.objects.get(pk=input.id)

            if not can_modify_project(project):
                return UpdateProject(
                    project=None, success=False, errors=["Permission denied"]
                )

            if hasattr(input, "name") and input.name:
                project.name = validate_project_name(input.name)

            if hasattr(input, "description") and input.description is not None:
                project.description = input.description

            if hasattr(input, "status") and input.status:
                project.status = input.status

            if hasattr(input, "due_date") and input.due_date is not None:
                project.due_date = input.due_date

            project.save()

            return UpdateProject(project=project, success=True, errors=[])
        except Project.DoesNotExist:
            return UpdateProject(
                project=None, success=False, errors=["Project not found"]
            )
        except Exception as e:
            return UpdateProject(project=None, success=False, errors=[str(e)])


class DeleteProject(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)

    success = graphene.Boolean()
    errors = graphene.List(graphene.String)

    @staticmethod
    @organization_required
    def mutate(root, info, id):
        try:
            project = Project.objects.get(pk=id)

            if not can_modify_project(project):
                return DeleteProject(success=False, errors=["Permission denied"])

            project.delete()

            return DeleteProject(success=True, errors=[])
        except Project.DoesNotExist:
            return DeleteProject(success=False, errors=["Project not found"])
        except Exception as e:
            return DeleteProject(success=False, errors=[str(e)])


class ProjectMutations(graphene.ObjectType):
    create_project = CreateProject.Field()
    update_project = UpdateProject.Field()
    delete_project = DeleteProject.Field()
