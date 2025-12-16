import pytest
from apps.core.constants import ProjectStatus, TaskStatus
from apps.core.tests.factories import ProjectFactory, TaskFactory, TaskCommentFactory
from .helpers import execute_query


@pytest.mark.django_db
class TestOrganizationQueries:
    def test_current_organization(self, graphql_client, organization):
        query = """
            query {
                currentOrganization {
                    id
                    name
                    slug
                }
            }
        """

        result = execute_query(graphql_client, query)
        assert result["data"]["currentOrganization"]["slug"] == organization.slug

    def test_organizations_list(self, graphql_client, organization):
        query = """
            query {
                organizations {
                    id
                    name
                }
            }
        """

        result = execute_query(graphql_client, query)
        assert len(result["data"]["organizations"]) >= 1


@pytest.mark.django_db
class TestProjectQueries:
    def test_project_by_id(self, graphql_client, project):
        query = """
            query($id: ID!) {
                project(id: $id) {
                    id
                    name
                    status
                }
            }
        """

        result = execute_query(graphql_client, query, variables={"id": project.id})
        assert result["data"]["project"]["name"] == project.name

    def test_projects_list(self, graphql_client, organization):
        ProjectFactory.create_batch(3, organization=organization)

        query = """
            query {
                projects {
                    id
                    name
                }
            }
        """

        result = execute_query(graphql_client, query)
        assert len(result["data"]["projects"]) == 3

    def test_projects_with_stats(self, graphql_client, project):
        TaskFactory.create_batch(5, project=project, status=TaskStatus.DONE)
        TaskFactory.create_batch(3, project=project, status=TaskStatus.TODO)

        query = """
            query($id: ID!) {
                project(id: $id) {
                    id
                    taskCount
                    completedTasksCount
                    completionRate
                    stats {
                        totalTasks
                        completedTasks
                        inProgressTasks
                        todoTasks
                    }
                }
            }
        """

        result = execute_query(graphql_client, query, variables={"id": project.id})
        assert result["data"]["project"]["taskCount"] == 8
        assert result["data"]["project"]["completedTasksCount"] == 5

    def test_projects_filter_by_status(self, graphql_client, organization):
        ProjectFactory.create_batch(
            2, organization=organization, status=ProjectStatus.ACTIVE
        )
        ProjectFactory.create_batch(
            1, organization=organization, status=ProjectStatus.COMPLETED
        )

        query = """
            query($filter: ProjectFilterInput) {
                projects(filter: $filter) {
                    id
                    status
                }
            }
        """

        variables = {"filter": {"status": [ProjectStatus.ACTIVE]}}
        result = execute_query(graphql_client, query, variables=variables)
        assert len(result["data"]["projects"]) == 2


@pytest.mark.django_db
class TestTaskQueries:
    def test_task_by_id(self, graphql_client, task):
        query = """
            query($id: ID!) {
                task(id: $id) {
                    id
                    title
                    status
                }
            }
        """

        result = execute_query(graphql_client, query, variables={"id": task.id})
        assert result["data"]["task"]["title"] == task.title

    def test_tasks_list(self, graphql_client, project):
        TaskFactory.create_batch(5, project=project)

        query = """
            query {
                tasks {
                    id
                    title
                }
            }
        """

        result = execute_query(graphql_client, query)
        assert len(result["data"]["tasks"]) == 5

    def test_tasks_filter_by_status(self, graphql_client, project):
        TaskFactory.create_batch(3, project=project, status=TaskStatus.TODO)
        TaskFactory.create_batch(2, project=project, status=TaskStatus.DONE)

        query = """
            query($filter: TaskFilterInput) {
                tasks(filter: $filter) {
                    id
                    status
                }
            }
        """

        variables = {"filter": {"status": [TaskStatus.TODO]}}
        result = execute_query(graphql_client, query, variables=variables)
        assert len(result["data"]["tasks"]) == 3

    def test_task_comments(self, graphql_client, task):
        TaskCommentFactory.create_batch(3, task=task)

        query = """
            query($taskId: ID!) {
                taskComments(taskId: $taskId) {
                    id
                    content
                    authorEmail
                }
            }
        """

        result = execute_query(graphql_client, query, variables={"taskId": task.id})
        assert len(result["data"]["taskComments"]) == 3


@pytest.mark.django_db
class TestConnectionQueries:
    def test_projects_connection(self, graphql_client, organization):
        ProjectFactory.create_batch(5, organization=organization)

        query = """
            query($first: Int) {
                projectsConnection(first: $first) {
                    edges {
                        node {
                            id
                            name
                        }
                        cursor
                    }
                    pageInfo {
                        hasNextPage
                        hasPreviousPage
                        startCursor
                        endCursor
                    }
                    totalCount
                }
            }
        """

        result = execute_query(graphql_client, query, variables={"first": 3})
        assert len(result["data"]["projectsConnection"]["edges"]) == 3
        assert result["data"]["projectsConnection"]["totalCount"] == 5
        assert result["data"]["projectsConnection"]["pageInfo"]["hasNextPage"] is True

    def test_tasks_connection(self, graphql_client, project):
        TaskFactory.create_batch(10, project=project)

        query = """
            query($first: Int) {
                tasksConnection(first: $first) {
                    edges {
                        node {
                            id
                            title
                        }
                    }
                    pageInfo {
                        hasNextPage
                    }
                    totalCount
                }
            }
        """

        result = execute_query(graphql_client, query, variables={"first": 5})
        assert len(result["data"]["tasksConnection"]["edges"]) == 5
        assert result["data"]["tasksConnection"]["totalCount"] == 10
