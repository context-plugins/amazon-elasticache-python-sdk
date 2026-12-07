from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.source_type_event import SourceTypeEventOrStr


class Event(SdkBaseModel):
    source_identifier: Optional[str] = Field(default=UNSET, alias="SourceIdentifier")
    """The identifier for the source of the event. For example, if the event occurred at the cluster level, the
    identifier would be the name of the cluster."""

    source_type: Optional[SourceTypeEventOrStr] = Field(default=UNSET, alias="SourceType")
    """Specifies the origin of this event - a cluster, a parameter group, a security group, etc."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The text of the event."""

    date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Date")
    """The date and time when the event occurred."""


class EventDict(TypedDict):
    source_identifier: NotRequired[str]
    source_type: NotRequired[SourceTypeEventOrStr]
    message: NotRequired[str]
    date: NotRequired[RFC3339DateTime]
