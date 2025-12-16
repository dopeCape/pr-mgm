import factory
from factory.django import DjangoModelFactory
from faker import Faker
from apps.core.models import Organization, Project, Task, TaskComment
from apps.core.constants import ProjectStatus, TaskStatus

fake = Faker()


class OrganizationFactory(DjangoModelFactory):
    class Meta:
        model = Organization

    name = factory.Faker("company")
    slug = factory.LazyAttribute(lambda obj: fake.slug())
    contact_email = factory.Faker("email")
    is_active = True


class ProjectFactory(DjangoModelFactory):
    class Meta:
        model = Project

    organization = factory.SubFactory(OrganizationFactory)
    name = factory.Faker("catch_phrase")
    description = factory.Faker("paragraph")
    status = ProjectStatus.ACTIVE
    due_date = factory.Faker("future_date")


class TaskFactory(DjangoModelFactory):
    class Meta:
        model = Task

    project = factory.SubFactory(ProjectFactory)
    title = factory.Faker("sentence")
    description = factory.Faker("paragraph")
    status = TaskStatus.TODO
    assignee_email = factory.Faker("email")
    priority = 0
    due_date = factory.Faker("future_datetime")


class TaskCommentFactory(DjangoModelFactory):
    class Meta:
        model = TaskComment

    task = factory.SubFactory(TaskFactory)
    content = factory.Faker("paragraph")
    author_email = factory.Faker("email")
