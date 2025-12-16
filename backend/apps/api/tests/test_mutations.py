import pytest
from apps.core.models import Project, Task, TaskComment
from apps.core.constants import ProjectStatus, TaskStatus
from .helpers import execute_mutation


@pytest.mark.django_db
class TestProjectMutations:
    def test_create_project(self, graphql_client, organization):
        mutation = """
            mutation($input: CreateProjectInput!) {
                createProject(input: $input) {
                    success
                    errors
                    project {
                        id
                        name
                        status
                    }
                }
            }
        """

        variables = {
            "input": {
                "name": "New Project",
                "description": "Test description",
                "status": ProjectStatus.ACTIVE,
            }
        }

        result = execute_mutation(graphql_client, mutation, variables)
        assert result["data"]["createProject"]["success"] is True
        assert result["data"]["createProject"]["project"]["name"] == "New Project"

        assert Project.objects.filter(name="New Project").exists()

    def test_update_project(self, graphql_client, project):
        mutation = """
            mutation($input: UpdateProjectInput!) {
                updateProject(input: $input) {
                    success
                    errors
                    project {
                        id
                        name
                        status
                    }
                }
            }
        """

        variables = {
            "input": {
                "id": str(project.id),
                "name": "Updated Name",
                "status": ProjectStatus.COMPLETED,
            }
        }

        result = execute_mutation(graphql_client, mutation, variables)
        assert result["data"]["updateProject"]["success"] is True
        assert result["data"]["updateProject"]["project"]["name"] == "Updated Name"

        project.refresh_from_db()
        assert project.name == "Updated Name"
        assert project.status == ProjectStatus.COMPLETED

    def test_delete_project(self, graphql_client, project):
        project_id = project.id

        mutation = """
            mutation($id: ID!) {
                deleteProject(id: $id) {
                    success
                    errors
                }
            }
        """

        result = execute_mutation(
            graphql_client, mutation, variables={"id": project_id}
        )
        assert result["data"]["deleteProject"]["success"] is True

        assert not Project.objects.filter(id=project_id).exists()


@pytest.mark.django_db
class TestTaskMutations:
    def test_create_task(self, graphql_client, project):
        mutation = """
            mutation($input: CreateTaskInput!) {
                createTask(input: $input) {
                    success
                    errors
                    task {
                        id
                        title
                        status
                        assigneeEmail
                    }
                }
            }
        """

        variables = {
            "input": {
                "projectId": str(project.id),
                "title": "New Task",
                "description": "Task description",
                "status": TaskStatus.TODO,
                "assigneeEmail": "test@example.com",
                "priority": 1,
            }
        }

        result = execute_mutation(graphql_client, mutation, variables)
        assert result["data"]["createTask"]["success"] is True
        assert result["data"]["createTask"]["task"]["title"] == "New Task"

        assert Task.objects.filter(title="New Task").exists()

    def test_update_task(self, graphql_client, task):
        mutation = """
            mutation($input: UpdateTaskInput!) {
                updateTask(input: $input) {
                    success
                    errors
                    task {
                        id
                        title
                        status
                    }
                }
            }
        """

        variables = {
            "input": {
                "id": str(task.id),
                "title": "Updated Task",
                "status": TaskStatus.DONE,
            }
        }

        result = execute_mutation(graphql_client, mutation, variables)
        assert result["data"]["updateTask"]["success"] is True
        assert result["data"]["updateTask"]["task"]["title"] == "Updated Task"

        task.refresh_from_db()
        assert task.title == "Updated Task"
        assert task.status == TaskStatus.DONE

    def test_delete_task(self, graphql_client, task):
        task_id = task.id

        mutation = """
            mutation($id: ID!) {
                deleteTask(id: $id) {
                    success
                    errors
                }
            }
        """

        result = execute_mutation(graphql_client, mutation, variables={"id": task_id})
        assert result["data"]["deleteTask"]["success"] is True

        assert not Task.objects.filter(id=task_id).exists()


@pytest.mark.django_db
class TestCommentMutations:
    def test_create_comment(self, graphql_client, task):
        mutation = """
            mutation($input: CreateCommentInput!) {
                createComment(input: $input) {
                    success
                    errors
                    comment {
                        id
                        content
                        authorEmail
                    }
                }
            }
        """

        variables = {
            "input": {
                "taskId": str(task.id),
                "content": "This is a comment",
                "authorEmail": "author@example.com",
            }
        }

        result = execute_mutation(graphql_client, mutation, variables)
        assert result["data"]["createComment"]["success"] is True
        assert (
            result["data"]["createComment"]["comment"]["content"] == "This is a comment"
        )

        assert TaskComment.objects.filter(content="This is a comment").exists()

    def test_update_comment(self, graphql_client, comment):
        mutation = """
            mutation($input: UpdateCommentInput!) {
                updateComment(input: $input) {
                    success
                    errors
                    comment {
                        id
                        content
                    }
                }
            }
        """

        variables = {
            "input": {"id": str(comment.id), "content": "Updated comment content"}
        }

        result = execute_mutation(graphql_client, mutation, variables)
        assert result["data"]["updateComment"]["success"] is True
        assert (
            result["data"]["updateComment"]["comment"]["content"]
            == "Updated comment content"
        )

        comment.refresh_from_db()
        assert comment.content == "Updated comment content"

    def test_delete_comment(self, graphql_client, comment):
        comment_id = comment.id

        mutation = """
            mutation($id: ID!) {
                deleteComment(id: $id) {
                    success
                    errors
                }
            }
        """

        result = execute_mutation(
            graphql_client, mutation, variables={"id": comment_id}
        )
        assert result["data"]["deleteComment"]["success"] is True

        assert not TaskComment.objects.filter(id=comment_id).exists()
