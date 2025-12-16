from apps.core.models import Project, Task, TaskComment


def serialize_project(project):
    return {
        "id": str(project.id),
        "name": project.name,
        "description": project.description,
        "status": project.status,
        "due_date": project.due_date.isoformat() if project.due_date else None,
        "created_at": project.created_at.isoformat(),
        "updated_at": project.updated_at.isoformat(),
    }


def serialize_task(task):
    return {
        "id": str(task.id),
        "project_id": str(task.project.id),
        "title": task.title,
        "description": task.description,
        "status": task.status,
        "assignee_email": task.assignee_email,
        "priority": task.priority,
        "due_date": task.due_date.isoformat() if task.due_date else None,
        "created_at": task.created_at.isoformat(),
        "updated_at": task.updated_at.isoformat(),
    }


def serialize_comment(comment):
    return {
        "id": str(comment.id),
        "task_id": str(comment.task.id),
        "content": comment.content,
        "author_email": comment.author_email,
        "created_at": comment.created_at.isoformat(),
        "updated_at": comment.updated_at.isoformat(),
    }


def serialize_event(event_type, obj):
    if isinstance(obj, Project):
        return {"event_type": event_type, "data": serialize_project(obj)}
    elif isinstance(obj, Task):
        return {"event_type": event_type, "data": serialize_task(obj)}
    elif isinstance(obj, TaskComment):
        return {"event_type": event_type, "data": serialize_comment(obj)}
    return {"event_type": event_type, "data": {}}
