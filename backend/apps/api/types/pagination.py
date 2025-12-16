import graphene
from graphene import relay


class PageInfo(graphene.ObjectType):
    has_next_page = graphene.Boolean(required=True)
    has_previous_page = graphene.Boolean(required=True)
    start_cursor = graphene.String()
    end_cursor = graphene.String()


class ProjectEdge(graphene.ObjectType):
    node = graphene.Field("apps.api.types.project.ProjectType", required=True)
    cursor = graphene.String(required=True)


class ProjectConnection(graphene.ObjectType):
    page_info = graphene.Field(PageInfo, required=True)
    edges = graphene.List(graphene.NonNull(ProjectEdge), required=True)
    total_count = graphene.Int()


class TaskEdge(graphene.ObjectType):
    node = graphene.Field("apps.api.types.task.TaskType", required=True)
    cursor = graphene.String(required=True)


class TaskConnection(graphene.ObjectType):
    page_info = graphene.Field(PageInfo, required=True)
    edges = graphene.List(graphene.NonNull(TaskEdge), required=True)
    total_count = graphene.Int()


class CommentEdge(graphene.ObjectType):
    node = graphene.Field("apps.api.types.comment.TaskCommentType", required=True)
    cursor = graphene.String(required=True)


class CommentConnection(graphene.ObjectType):
    page_info = graphene.Field(PageInfo, required=True)
    edges = graphene.List(graphene.NonNull(CommentEdge), required=True)
    total_count = graphene.Int()


def build_connection(queryset, first=None, after=None, last=None, before=None):
    import base64

    total_count = queryset.count()

    if after:
        after_id = int(base64.b64decode(after).decode())
        queryset = queryset.filter(id__gt=after_id)

    if before:
        before_id = int(base64.b64decode(before).decode())
        queryset = queryset.filter(id__lt=before_id)

    if first:
        queryset = queryset[: first + 1]
        has_next = len(queryset) > first
        if has_next:
            queryset = queryset[:first]
    else:
        has_next = False

    if last:
        queryset = list(queryset)
        has_previous = len(queryset) > last
        if has_previous:
            queryset = queryset[-last:]
        else:
            has_previous = False
    else:
        has_previous = bool(after)

    items = list(queryset)

    edges = [
        {"node": item, "cursor": base64.b64encode(str(item.id).encode()).decode()}
        for item in items
    ]

    page_info = PageInfo(
        has_next_page=has_next,
        has_previous_page=has_previous,
        start_cursor=edges[0]["cursor"] if edges else None,
        end_cursor=edges[-1]["cursor"] if edges else None,
    )

    return {"page_info": page_info, "edges": edges, "total_count": total_count}
