from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .service_update import ServiceUpdate, ServiceUpdateDict


class ServiceUpdatesMessage(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional marker returned from a prior request. Use this marker for pagination of results from this operation.
    If this parameter is specified, the response includes only records beyond the marker, up to the value specified by
    MaxRecords."""

    service_updates: Optional[list[ServiceUpdate]] = Field(default=UNSET, alias="ServiceUpdates")
    """A list of service updates"""


class ServiceUpdatesMessageDict(TypedDict):
    marker: NotRequired[str]
    service_updates: NotRequired[list[ServiceUpdateDict]]
