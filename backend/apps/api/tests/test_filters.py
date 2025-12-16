import pytest
from datetime import datetime, timedelta
from apps.core.constants import ProjectStatus, TaskStatus
from apps.core.tests.factories import ProjectFactory, TaskFactory
from .helpers import execute_query


@pytest.mark.django_db
class TestAdvancedFiltering:
    def test_project_date_range_filter(self, graphql_client, organization):
        now = datetime.now()
        ProjectFactory(organization=organization, created_at=now - timedelta(days=10))
        ProjectFactory(organization=organization, created_at=now - timedelta(days=5))
        ProjectFactory(organization=organization, created_at=now)

        query = """
            query($filter: ProjectFilterInput) {
                projects(filter: $filter) {
                    id
                }
            }
        """

        variables = {"filter": {"createdAfter": (now - timedelta(days=7)).isoformat()}}

        result = execute_query(graphql_client, query, variables)
        assert len(result["data"]["projects"]) == 2

    def test_task_multiple_status_filter(self, graphql_client, project):
        TaskFactory.create_batch(2, project=project, status=TaskStatus.TODO)
        TaskFactory.create_batch(2, project=project, status=TaskStatus.IN_PROGRESS)
        TaskFactory.create_batch(1, project=project, status=TaskStatus.DONE)

        query = """
            query($filter: TaskFilterInput) {
                tasks(filter: $filter) {
                    id
                    status
                }
            }
        """

        variables = {"filter": {"status": [TaskStatus.TODO, TaskStatus.IN_PROGRESS]}}

        result = execute_query(graphql_client, query, variables)
        assert len(result["data"]["tasks"]) == 4

    def test_task_priority_range_filter(self, graphql_client, project):
        TaskFactory(project=project, priority=0)
        TaskFactory(project=project, priority=1)
        TaskFactory.create_batch(2, project=project, priority=2)
        TaskFactory(project=project, priority=3)

        query = """
            query($filter: TaskFilterInput) {
                tasks(filter: $filter) {
                    id
                    priority
                }
            }
        """

        variables = {"filter": {"priorityGte": 2}}

        result = execute_query(graphql_client, query, variables)
        assert len(result["data"]["tasks"]) == 3

    def test_search_across_fields(self, graphql_client, project):
        TaskFactory(project=project, title="Backend development", description="Python")
        TaskFactory(project=project, title="Frontend work", description="React")
        TaskFactory(project=project, title="Testing", description="Python tests")

        query = """
            query($filter: TaskFilterInput) {
                tasks(filter: $filter) {
                    id
                    title
                }
            }
        """

        variables = {"filter": {"search": "Python"}}

        result = execute_query(graphql_client, query, variables)
        assert len(result["data"]["tasks"]) == 2
