import graphene
from graphene_django.debug import DjangoDebug

from .queries.organization import OrganizationQuery
from .queries.project import ProjectQuery
from .queries.task import TaskQuery
from .queries.stats import StatsQuery

from .mutations.organization import OrganizationMutations
from .mutations.project import ProjectMutations
from .mutations.task import TaskMutations
from .mutations.comment import CommentMutations


class Query(
    OrganizationQuery, ProjectQuery, TaskQuery, StatsQuery, graphene.ObjectType
):
    debug = graphene.Field(DjangoDebug, name="_debug")


class Mutation(
    OrganizationMutations,
    ProjectMutations,
    TaskMutations,
    CommentMutations,
    graphene.ObjectType,
):
    pass


schema = graphene.Schema(
    query=Query,
    mutation=Mutation,
)
