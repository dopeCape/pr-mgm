import graphene


class EventPayload(graphene.ObjectType):
    event_type = graphene.String(required=True)
    data = graphene.JSONString(required=True)
    timestamp = graphene.DateTime()

    def resolve_timestamp(self, info):
        from django.utils import timezone

        return timezone.now()
