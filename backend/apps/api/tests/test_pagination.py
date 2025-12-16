import pytest
from apps.core.tests.factories import ProjectFactory, TaskFactory
from .helpers import execute_query


@pytest.mark.django_db
class TestCursorPagination:
    def test_first_n_items(self, graphql_client, organization):
        ProjectFactory.create_batch(10, organization=organization)

        query = """
            query($first: Int) {
                projectsConnection(first: $first) {
                    edges {
                        node {
                            id
                        }
                    }
                    pageInfo {
                        hasNextPage
                    }
                }
            }
        """

        result = execute_query(graphql_client, query, variables={"first": 5})
        assert len(result["data"]["projectsConnection"]["edges"]) == 5
        assert result["data"]["projectsConnection"]["pageInfo"]["hasNextPage"] is True

    def test_pagination_with_cursor(self, graphql_client, organization):
        ProjectFactory.create_batch(10, organization=organization)

        query_first = """
            query {
                projectsConnection(first: 3) {
                    edges {
                        cursor
                    }
                    pageInfo {
                        endCursor
                    }
                }
            }
        """

        result_first = execute_query(graphql_client, query_first)
        end_cursor = result_first["data"]["projectsConnection"]["pageInfo"]["endCursor"]

        query_next = """
            query($after: String) {
                projectsConnection(first: 3, after: $after) {
                    edges {
                        node {
                            id
                        }
                    }
                }
            }
        """

        result_next = execute_query(
            graphql_client, query_next, variables={"after": end_cursor}
        )
        assert len(result_next["data"]["projectsConnection"]["edges"]) == 3
