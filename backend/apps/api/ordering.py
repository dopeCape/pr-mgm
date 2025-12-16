def apply_ordering(queryset, order_by):
    if not order_by:
        return queryset

    field = order_by.get("field", "created_at")
    direction = order_by.get("direction", "ASC")

    order_prefix = "" if direction == "ASC" else "-"
    return queryset.order_by(f"{order_prefix}{field}")


def get_valid_order_fields(model):
    return [
        f.name
        for f in model._meta.get_fields()
        if not f.many_to_many and not f.one_to_many
    ]
