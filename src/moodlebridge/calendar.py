"""Local RFC 5545 export of authorized deadline records."""

from __future__ import annotations

import hashlib
import json
from collections.abc import Sequence
from datetime import datetime

from ._shared.calendar import CalendarEvent, render
from .errors import ProtocolError
from .models import Deadline


def _uid(item: Deadline, site: str, user_id: int) -> str:
    # Timeline IDs are site-local. Fallback records have no event ID, but
    # their activity URLs contain a stable course-module ID.
    identity = (
        ["event", item.event_id]
        if item.event_id
        else ["activity", item.course_id, item.activity, item.url]
    )
    payload = json.dumps([site, user_id, identity], separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest() + "@moodlebridge"


def render_calendar(
    items: Sequence[Deadline], *, site: str, user_id: int, stamp: datetime
) -> bytes:
    """Preserve the public identity and projection contract."""
    events = [
        CalendarEvent(_uid(item, site, user_id), item.due, item.name, item.course_name)
        for item in items
    ]
    if len({event.uid for event in events}) != len(events):
        raise ProtocolError("duplicate_calendar_identity", "Duplicate calendar event identity.")
    return render(events, stamp=stamp)
