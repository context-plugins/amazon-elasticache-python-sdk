from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event import Event, EventDict


class EventsMessage(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """Provides an identifier to allow retrieval of paginated results."""

    events: Optional[list[Event]] = Field(default=UNSET, alias="Events")
    """A list of events. Each element in the list contains detailed information about one event."""


class EventsMessageDict(TypedDict):
    marker: NotRequired[str]
    events: NotRequired[list[EventDict]]
