from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CacheEngineVersion(SdkBaseModel):
    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """The name of the cache engine."""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """The version number of the cache engine."""

    cache_parameter_group_family: Optional[str] = Field(default=UNSET, alias="CacheParameterGroupFamily")
    """The name of the cache parameter group family associated with this cache engine. Valid values are: memcached1.4 |
    memcached1.5 | memcached1.6 | redis2.6 | redis2.8 | redis3.2 | redis4.0 | redis5.0 | redis6.x | redis7"""

    cache_engine_description: Optional[str] = Field(default=UNSET, alias="CacheEngineDescription")
    """The description of the cache engine."""

    cache_engine_version_description: Optional[str] = Field(default=UNSET, alias="CacheEngineVersionDescription")
    """The description of the cache engine version."""


class CacheEngineVersionDict(TypedDict):
    engine: NotRequired[str]
    engine_version: NotRequired[str]
    cache_parameter_group_family: NotRequired[str]
    cache_engine_description: NotRequired[str]
    cache_engine_version_description: NotRequired[str]
