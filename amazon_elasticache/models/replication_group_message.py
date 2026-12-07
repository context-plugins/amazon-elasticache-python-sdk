from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .replication_group import ReplicationGroup, ReplicationGroupDict


class ReplicationGroupMessage(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """Provides an identifier to allow retrieval of paginated results."""

    replication_groups: Optional[list[ReplicationGroup]] = Field(default=UNSET, alias="ReplicationGroups")
    """A list of replication groups. Each item in the list contains detailed information about one replication group."""


class ReplicationGroupMessageDict(TypedDict):
    marker: NotRequired[str]
    replication_groups: NotRequired[list[ReplicationGroupDict]]
