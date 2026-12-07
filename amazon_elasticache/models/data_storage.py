from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataStorage(SdkBaseModel):
    maximum: Optional[int] = Field(default=UNSET, alias="Maximum")
    """The upper limit for data storage the cache is set to use."""

    minimum: Optional[int] = Field(default=UNSET, alias="Minimum")
    """The lower limit for data storage the cache is set to use."""

    unit: Literal["GB"] = Field(default="GB", alias="Unit")
    """The unit that the storage is measured in, in GB."""


class DataStorageDict(TypedDict):
    maximum: NotRequired[int]
    minimum: NotRequired[int]
    unit: Literal["GB"]
