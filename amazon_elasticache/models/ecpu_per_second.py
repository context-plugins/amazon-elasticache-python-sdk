from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EcpuPerSecond(SdkBaseModel):
    maximum: Optional[int] = Field(default=UNSET, alias="Maximum")
    """The configuration for the maximum number of ECPUs the cache can consume per second."""

    minimum: Optional[int] = Field(default=UNSET, alias="Minimum")
    """The configuration for the minimum number of ECPUs the cache should be able consume per second."""


class EcpuPerSecondDict(TypedDict):
    maximum: NotRequired[int]
    minimum: NotRequired[int]
