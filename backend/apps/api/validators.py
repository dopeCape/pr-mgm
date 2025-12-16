from apps.core.validators import (
    validate_email,
    validate_project_name,
    validate_task_title,
    validate_comment_content,
    validate_organization_slug,
)


def validate_project_input(input_data):
    if "name" in input_data:
        validate_project_name(input_data["name"])

    return True


def validate_task_input(input_data):
    if "title" in input_data:
        validate_task_title(input_data["title"])

    if "assignee_email" in input_data and input_data["assignee_email"]:
        validate_email(input_data["assignee_email"])

    return True


def validate_comment_input(input_data):
    if "content" in input_data:
        validate_comment_content(input_data["content"])

    if "author_email" in input_data:
        validate_email(input_data["author_email"])

    return True


def validate_organization_input(input_data):
    if "slug" in input_data:
        validate_organization_slug(input_data["slug"])

    if "contact_email" in input_data:
        validate_email(input_data["contact_email"])

    return True
