from apps.core.models import Project, Task, TaskComment


def resolve_project_by_id(id):
    try:
        return Project.objects.get(pk=id)
    except Project.DoesNotExist:
        return None


def resolve_task_by_id(id):
    try:
        return Task.objects.get(pk=id)
    except Task.DoesNotExist:
        return None


def resolve_comment_by_id(id):
    try:
        return TaskComment.objects.get(pk=id)
    except TaskComment.DoesNotExist:
        return None


def resolve_tasks_by_project(project_id):
    return Task.objects.filter(project_id=project_id)


def resolve_comments_by_task(task_id):
    return TaskComment.objects.filter(task_id=task_id)
