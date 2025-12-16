from django.core.exceptions import ValidationError as DjangoValidationError
from django.core.validators import EmailValidator
from .exceptions import ValidationError


def validate_email(email):
    validator = EmailValidator()
    try:
        validator(email)
    except DjangoValidationError:
        raise ValidationError(f"Invalid email format: {email}")
    return email


def validate_project_name(name):
    if not name or not name.strip():
        raise ValidationError("Project name cannot be empty")
    if len(name) > 200:
        raise ValidationError("Project name cannot exceed 200 characters")
    return name.strip()


def validate_task_title(title):
    if not title or not title.strip():
        raise ValidationError("Task title cannot be empty")
    if len(title) > 200:
        raise ValidationError("Task title cannot exceed 200 characters")
    return title.strip()


def validate_comment_content(content):
    if not content or not content.strip():
        raise ValidationError("Comment content cannot be empty")
    if len(content) > 5000:
        raise ValidationError("Comment content cannot exceed 5000 characters")
    return content.strip()


def validate_organization_slug(slug):
    import re

    if not slug:
        raise ValidationError("Organization slug cannot be empty")
    if not re.match(r"^[a-z0-9-]+$", slug):
        raise ValidationError(
            "Slug can only contain lowercase letters, numbers, and hyphens"
        )
    if len(slug) > 100:
        raise ValidationError("Slug cannot exceed 100 characters")
    return slug
