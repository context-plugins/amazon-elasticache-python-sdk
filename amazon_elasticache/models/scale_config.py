from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ScaleConfig(SdkBaseModel):
    scale_percentage: Optional[int] = Field(default=UNSET, alias="ScalePercentage")
    """The percentage by which to scale the Memcached cluster, either horizontally by adding nodes or vertically by
    increasing resources."""

    scale_interval_minutes: Optional[int] = Field(default=UNSET, alias="ScaleIntervalMinutes")
    """The time interval in seconds between scaling operations when performing gradual scaling for a Memcached
    cluster."""


class ScaleConfigDict(TypedDict):
    scale_percentage: NotRequired[int]
    scale_interval_minutes: NotRequired[int]
