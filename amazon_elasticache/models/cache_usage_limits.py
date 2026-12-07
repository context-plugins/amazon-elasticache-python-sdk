from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_storage import DataStorage, DataStorageDict
from .ecpu_per_second import EcpuPerSecond, EcpuPerSecondDict


class CacheUsageLimits(SdkBaseModel):
    data_storage: Optional[DataStorage] = Field(default=UNSET, alias="DataStorage")
    ecpu_per_second: Optional[EcpuPerSecond] = Field(default=UNSET, alias="ECPUPerSecond")


class CacheUsageLimitsDict(TypedDict):
    data_storage: NotRequired[DataStorageDict]
    ecpu_per_second: NotRequired[EcpuPerSecondDict]
