from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cache_engine_version import CacheEngineVersion, CacheEngineVersionDict


class CacheEngineVersionMessage(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """Provides an identifier to allow retrieval of paginated results."""

    cache_engine_versions: Optional[list[CacheEngineVersion]] = Field(default=UNSET, alias="CacheEngineVersions")
    """A list of cache engine version details. Each element in the list contains detailed information about one cache
    engine version."""


class CacheEngineVersionMessageDict(TypedDict):
    marker: NotRequired[str]
    cache_engine_versions: NotRequired[list[CacheEngineVersionDict]]
