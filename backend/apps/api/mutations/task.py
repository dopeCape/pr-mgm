import graphene
from apps.core.models import Task, Project
from apps.core.permissions import can_create_task, can_modify_task
from apps.api.types import TaskType
from apps.api.inputs.task import CreateTaskInput, UpdateTaskInput
from apps.core.validators import validate_task_title
from apps.api.decorators import organization_required


class CreateTask(graphene.Mutation):
    class Arguments:
        input = CreateTaskInput(required=True)

    task = graphene.Field(TaskType)
    success = graphene.Boolean()
    errors = graphene.List(graphene.String)

    @staticmethod
    @organization_required
    def mutate(root, info, input):
        try:
            project = Project.objects.get(pk=input.project_id)

            if not can_create_task(project):
                return CreateTask(
                    task=None, success=False, errors=["Permission denied"]
                )

            validate_task_title(input.title)

            task = Task.objects.create(
                project=project,
                title=input.title,
                description=input.get("description", ""),
                status=input.get("status", "TODO"),
                assignee_email=input.get("assignee_email", ""),
                due_date=input.get("due_date"),
                priority=input.get("priority", 0),
            )

            return CreateTask(task=task, success=True, errors=[])
        except Project.DoesNotExist:
            return CreateTask(task=None, success=False, errors=["Project not found"])
        except Exception as e:
            return CreateTask(task=None, success=False, errors=[str(e)])


class UpdateTask(graphene.Mutation):
    class Arguments:
        input = UpdateTaskInput(required=True)

    task = graphene.Field(TaskType)
    success = graphene.Boolean()
    errors = graphene.List(graphene.String)

    @staticmethod
    @organization_required
    def mutate(root, info, input):
        try:
            task = Task.objects.get(pk=input.id)

            if not can_modify_task(task):
                return UpdateTask(
                    task=None, success=False, errors=["Permission denied"]
                )

            if hasattr(input, "title") and input.title:
                task.title = validate_task_title(input.title)

            if hasattr(input, "description") and input.description is not None:
                task.description = input.description

            if hasattr(input, "status") and input.status:
                task.status = input.status

            if hasattr(input, "assignee_email") and input.assignee_email is not None:
                task.assignee_email = input.assignee_email

            if hasattr(input, "due_date") and input.due_date is not None:
                task.due_date = input.due_date

            if hasattr(input, "priority") and input.priority is not None:
                task.priority = input.priority

            task.save()

            return UpdateTask(task=task, success=True, errors=[])
        except Task.DoesNotExist:
            return UpdateTask(task=None, success=False, errors=["Task not found"])
        except Exception as e:
            return UpdateTask(task=None, success=False, errors=[str(e)])


class DeleteTask(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)

    success = graphene.Boolean()
    errors = graphene.List(graphene.String)

    @staticmethod
    @organization_required
    def mutate(root, info, id):
        try:
            task = Task.objects.get(pk=id)

            if not can_modify_task(task):
                return DeleteTask(success=False, errors=["Permission denied"])

            task.delete()

            return DeleteTask(success=True, errors=[])
        except Task.DoesNotExist:
            return DeleteTask(success=False, errors=["Task not found"])
        except Exception as e:
            return DeleteTask(success=False, errors=[str(e)])


class TaskMutations(graphene.ObjectType):
    create_task = CreateTask.Field()
    update_task = UpdateTask.Field()
    delete_task = DeleteTask.Field()
