from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .snapshot import Snapshot, SnapshotDict


class DescribeSnapshotsListMessage(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional marker returned from a prior request. Use this marker for pagination of results from this operation.
    If this parameter is specified, the response includes only records beyond the marker, up to the value specified by
    MaxRecords."""

    snapshots: Optional[list[Snapshot]] = Field(default=UNSET, alias="Snapshots")
    """A list of snapshots. Each item in the list contains detailed information about one snapshot."""


class DescribeSnapshotsListMessageDict(TypedDict):
    marker: NotRequired[str]
    snapshots: NotRequired[list[SnapshotDict]]
