import base64
from typing import List, Optional


def encode_cursor(value):
    return base64.b64encode(str(value).encode()).decode()


def decode_cursor(cursor):
    return int(base64.b64decode(cursor).decode())


class Connection:
    def __init__(self, queryset, first=None, after=None, last=None, before=None):
        self.queryset = queryset
        self.first = first
        self.after = after
        self.last = last
        self.before = before

    def get_page_info(self):
        return {
            "has_next_page": self._has_next_page(),
            "has_previous_page": self._has_previous_page(),
            "start_cursor": self._get_start_cursor(),
            "end_cursor": self._get_end_cursor(),
        }

    def get_edges(self):
        items = self._get_items()
        return [{"node": item, "cursor": encode_cursor(item.id)} for item in items]

    def _get_items(self):
        queryset = self.queryset

        if self.after:
            after_id = decode_cursor(self.after)
            queryset = queryset.filter(id__gt=after_id)

        if self.before:
            before_id = decode_cursor(self.before)
            queryset = queryset.filter(id__lt=before_id)

        if self.first:
            queryset = queryset[: self.first]

        if self.last:
            items = list(queryset)
            return items[-self.last :] if len(items) > self.last else items

        return list(queryset)

    def _has_next_page(self):
        if not self.first:
            return False

        queryset = self.queryset
        if self.after:
            after_id = decode_cursor(self.after)
            queryset = queryset.filter(id__gt=after_id)

        return queryset.count() > self.first

    def _has_previous_page(self):
        return bool(self.after)

    def _get_start_cursor(self):
        items = self._get_items()
        return encode_cursor(items[0].id) if items else None

    def _get_end_cursor(self):
        items = self._get_items()
        return encode_cursor(items[-1].id) if items else None
