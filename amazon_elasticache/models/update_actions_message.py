from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .update_action import UpdateAction, UpdateActionDict


class UpdateActionsMessage(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional marker returned from a prior request. Use this marker for pagination of results from this operation.
    If this parameter is specified, the response includes only records beyond the marker, up to the value specified by
    MaxRecords."""

    update_actions: Optional[list[UpdateAction]] = Field(default=UNSET, alias="UpdateActions")
    """Returns a list of update actions"""


class UpdateActionsMessageDict(TypedDict):
    marker: NotRequired[str]
    update_actions: NotRequired[list[UpdateActionDict]]
