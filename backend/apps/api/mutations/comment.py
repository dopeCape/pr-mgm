import graphene
from apps.core.models import TaskComment, Task
from apps.core.permissions import can_add_comment
from apps.api.types import TaskCommentType
from apps.api.inputs.task import CreateCommentInput, UpdateCommentInput
from apps.core.validators import validate_comment_content, validate_email
from apps.api.decorators import organization_required


class CreateComment(graphene.Mutation):
    class Arguments:
        input = CreateCommentInput(required=True)

    comment = graphene.Field(TaskCommentType)
    success = graphene.Boolean()
    errors = graphene.List(graphene.String)

    @staticmethod
    @organization_required
    def mutate(root, info, input):
        try:
            task = Task.objects.get(pk=input.task_id)

            if not can_add_comment(task):
                return CreateComment(
                    comment=None, success=False, errors=["Permission denied"]
                )

            validate_comment_content(input.content)
            validate_email(input.author_email)

            comment = TaskComment.objects.create(
                task=task, content=input.content, author_email=input.author_email
            )

            return CreateComment(comment=comment, success=True, errors=[])
        except Task.DoesNotExist:
            return CreateComment(comment=None, success=False, errors=["Task not found"])
        except Exception as e:
            return CreateComment(comment=None, success=False, errors=[str(e)])


class UpdateComment(graphene.Mutation):
    class Arguments:
        input = UpdateCommentInput(required=True)

    comment = graphene.Field(TaskCommentType)
    success = graphene.Boolean()
    errors = graphene.List(graphene.String)

    @staticmethod
    @organization_required
    def mutate(root, info, input):
        try:
            comment = TaskComment.objects.get(pk=input.id)

            if not can_add_comment(comment.task):
                return UpdateComment(
                    comment=None, success=False, errors=["Permission denied"]
                )

            comment.content = validate_comment_content(input.content)
            comment.save()

            return UpdateComment(comment=comment, success=True, errors=[])
        except TaskComment.DoesNotExist:
            return UpdateComment(
                comment=None, success=False, errors=["Comment not found"]
            )
        except Exception as e:
            return UpdateComment(comment=None, success=False, errors=[str(e)])


class DeleteComment(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)

    success = graphene.Boolean()
    errors = graphene.List(graphene.String)

    @staticmethod
    @organization_required
    def mutate(root, info, id):
        try:
            comment = TaskComment.objects.get(pk=id)

            if not can_add_comment(comment.task):
                return DeleteComment(success=False, errors=["Permission denied"])

            comment.delete()

            return DeleteComment(success=True, errors=[])
        except TaskComment.DoesNotExist:
            return DeleteComment(success=False, errors=["Comment not found"])
        except Exception as e:
            return DeleteComment(success=False, errors=[str(e)])


class CommentMutations(graphene.ObjectType):
    create_comment = CreateComment.Field()
    update_comment = UpdateComment.Field()
    delete_comment = DeleteComment.Field()
