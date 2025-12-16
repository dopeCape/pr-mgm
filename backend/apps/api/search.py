from django.db.models import Q


def search_projects(queryset, query):
    if not query:
        return queryset

    return queryset.filter(Q(name__icontains=query) | Q(description__icontains=query))


def search_tasks(queryset, query):
    if not query:
        return queryset

    return queryset.filter(
        Q(title__icontains=query)
        | Q(description__icontains=query)
        | Q(assignee_email__icontains=query)
    )


def search_comments(queryset, query):
    if not query:
        return queryset

    return queryset.filter(
        Q(content__icontains=query) | Q(author_email__icontains=query)
    )
