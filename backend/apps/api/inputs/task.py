import graphene
from apps.core.constants import TaskStatus


class CreateTaskInput(graphene.InputObjectType):
    project_id = graphene.ID(required=True)
    title = graphene.String(required=True)
    description = graphene.String()
    status = graphene.String(default_value=TaskStatus.TODO)
    assignee_email = graphene.String()
    due_date = graphene.DateTime()
    priority = graphene.Int(default_value=0)


class UpdateTaskInput(graphene.InputObjectType):
    id = graphene.ID(required=True)
    title = graphene.String()
    description = graphene.String()
    status = graphene.String()
    assignee_email = graphene.String()
    due_date = graphene.DateTime()
    priority = graphene.Int()


class TaskFilterInput(graphene.InputObjectType):
    title = graphene.String()
    status = graphene.List(graphene.String)
    assignee_email = graphene.String()
    project_id = graphene.ID()
    priority = graphene.Int()
    priority_gte = graphene.Int()
    priority_lte = graphene.Int()
    created_after = graphene.DateTime()
    created_before = graphene.DateTime()
    due_after = graphene.DateTime()
    due_before = graphene.DateTime()
    search = graphene.String()


class TaskOrderInput(graphene.InputObjectType):
    field = graphene.String(required=True)
    direction = graphene.String(default_value="ASC")


class CreateCommentInput(graphene.InputObjectType):
    task_id = graphene.ID(required=True)
    content = graphene.String(required=True)
    author_email = graphene.String(required=True)


class UpdateCommentInput(graphene.InputObjectType):
    id = graphene.ID(required=True)
    content = graphene.String(required=True)
