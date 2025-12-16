import pytest
from apps.core.constants import ProjectStatus, TaskStatus
from apps.core.tests.factories import ProjectFactory, TaskFactory
from .helpers import execute_query


@pytest.mark.django_db
class TestStatistics:
    def test_organization_stats(self, graphql_client, organization):
        project1 = ProjectFactory(
            organization=organization, status=ProjectStatus.ACTIVE
        )
        project2 = ProjectFactory(
            organization=organization, status=ProjectStatus.COMPLETED
        )

        TaskFactory.create_batch(5, project=project1, status=TaskStatus.TODO)
        TaskFactory.create_batch(3, project=project1, status=TaskStatus.DONE)
        TaskFactory.create_batch(2, project=project2, status=TaskStatus.DONE)

        query = """
            query {
                organizationStats {
                    projectStats {
                        totalProjects
                        activeProjects
                        completedProjects
                    }
                    taskStats {
                        totalTasks
                        todoTasks
                        doneTasks
                    }
                    completionRate
                }
            }
        """

        result = execute_query(graphql_client, query)
        stats = result["data"]["organizationStats"]

        assert stats["projectStats"]["totalProjects"] == 2
        assert stats["projectStats"]["activeProjects"] == 1
        assert stats["taskStats"]["totalTasks"] == 10
        assert stats["taskStats"]["doneTasks"] == 5

    def test_project_stats(self, graphql_client, organization):
        query = """
            query {
                projectStats {
                    totalProjects
                    activeProjects
                    completedProjects
                    onHoldProjects
                }
            }
        """

        ProjectFactory.create_batch(
            3, organization=organization, status=ProjectStatus.ACTIVE
        )
        ProjectFactory.create_batch(
            2, organization=organization, status=ProjectStatus.COMPLETED
        )
        ProjectFactory(organization=organization, status=ProjectStatus.ON_HOLD)

        result = execute_query(graphql_client, query)
        stats = result["data"]["projectStats"]

        assert stats["totalProjects"] == 6
        assert stats["activeProjects"] == 3
        assert stats["completedProjects"] == 2
        assert stats["onHoldProjects"] == 1
