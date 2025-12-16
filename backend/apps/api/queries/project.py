import graphene
from apps.core.models import Project
from apps.core.filters import ProjectFilter
from apps.api.types import ProjectType, ProjectConnection
from apps.api.types.pagination import build_connection
from apps.api.inputs.project import ProjectFilterInput, ProjectOrderInput
from apps.api.decorators import organization_required


class ProjectQuery(graphene.ObjectType):
    project = graphene.Field(ProjectType, id=graphene.ID(required=True))

    projects = graphene.List(
        ProjectType,
        filter=ProjectFilterInput(),
        order_by=ProjectOrderInput(),
        limit=graphene.Int(),
        offset=graphene.Int(),
    )

    projects_connection = graphene.Field(
        ProjectConnection,
        filter=ProjectFilterInput(),
        order_by=ProjectOrderInput(),
        first=graphene.Int(),
        after=graphene.String(),
        last=graphene.Int(),
        before=graphene.String(),
    )

    @organization_required
    def resolve_project(self, info, id):
        try:
            return Project.objects.get(pk=id)
        except Project.DoesNotExist:
            return None

    @organization_required
    def resolve_projects(
        self, info, filter=None, order_by=None, limit=None, offset=None
    ):
        queryset = Project.objects.with_task_stats()

        if filter:
            filterset = ProjectFilter(filter, queryset=queryset)
            queryset = filterset.qs

        if order_by:
            field = order_by.get("field", "created_at")
            direction = order_by.get("direction", "ASC")
            order_prefix = "" if direction == "ASC" else "-"
            queryset = queryset.order_by(f"{order_prefix}{field}")

        if offset:
            queryset = queryset[offset:]

        if limit:
            queryset = queryset[:limit]

        return queryset

    @organization_required
    def resolve_projects_connection(
        self,
        info,
        filter=None,
        order_by=None,
        first=None,
        after=None,
        last=None,
        before=None,
    ):
        queryset = Project.objects.with_task_stats()

        if filter:
            filterset = ProjectFilter(filter, queryset=queryset)
            queryset = filterset.qs

        if order_by:
            field = order_by.get("field", "created_at")
            direction = order_by.get("direction", "ASC")
            order_prefix = "" if direction == "ASC" else "-"
            queryset = queryset.order_by(f"{order_prefix}{field}")

        connection_data = build_connection(queryset, first, after, last, before)

        from apps.api.types.pagination import ProjectConnection, ProjectEdge

        return ProjectConnection(
            page_info=connection_data["page_info"],
            edges=[ProjectEdge(**edge) for edge in connection_data["edges"]],
            total_count=connection_data["total_count"],
        )
