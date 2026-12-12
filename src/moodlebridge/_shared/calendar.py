"""RFC 5545 deadline snapshots from caller-authorized, projected events."""

import re
import unicodedata
from collections.abc import Sequence
from dataclasses import dataclass
from datetime import UTC, datetime

_UID = re.compile(r"[a-f0-9]{64}(?:@moodlebridge)?")


@dataclass(frozen=True, slots=True)
class CalendarEvent:
    uid: str
    due: datetime
    summary: str
    description: str | None = None


def _text(value: str) -> str:
    value = value.replace("\r\n", "\n").replace("\r", "\n")
    value = "".join(c for c in value if c == "\n" or unicodedata.category(c) != "Cc")
    return value.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n")


def _fold(line: str) -> bytes:
    result = bytearray()
    width = 0
    for char in line:
        encoded = char.encode("utf-8")
        if width + len(encoded) > 75:
            result.extend(b"\r\n ")
            width = 1
        result.extend(encoded)
        width += len(encoded)
    return bytes(result)


def _utc(value: datetime) -> str:
    if value.utcoffset() is None:
        raise ValueError("Calendar timestamps must be timezone-aware.")
    return value.astimezone(UTC).strftime("%Y%m%dT%H%M%SZ")


def render(events: Sequence[CalendarEvent], *, stamp: datetime) -> bytes:
    if not events:
        raise ValueError("An iCalendar export requires at least one event.")
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//MoodleBridge//Deadlines//EN"]
    timestamp = _utc(stamp)
    for event in events:
        if not isinstance(event.uid, str) or not _UID.fullmatch(event.uid):
            raise ValueError("Invalid calendar event identity.")
        lines.extend(
            [
                "BEGIN:VEVENT",
                "UID:" + event.uid,
                "DTSTAMP:" + timestamp,
                "DTSTART:" + _utc(event.due),
                "DURATION:PT1M",
                "TRANSP:TRANSPARENT",
                "SUMMARY:" + _text(event.summary),
            ]
        )
        if event.description is not None:
            lines.append("DESCRIPTION:" + _text(event.description))
        lines.append("END:VEVENT")
    lines.append("END:VCALENDAR")
    return b"\r\n".join(_fold(line) for line in lines) + b"\r\n"
