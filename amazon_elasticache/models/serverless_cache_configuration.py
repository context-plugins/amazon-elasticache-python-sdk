from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServerlessCacheConfiguration(SdkBaseModel):
    serverless_cache_name: Optional[str] = Field(default=UNSET, alias="ServerlessCacheName")
    """The identifier of a serverless cache."""

    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """The engine that the serverless cache is configured with."""

    major_engine_version: Optional[str] = Field(default=UNSET, alias="MajorEngineVersion")
    """The engine version number that the serverless cache is configured with."""


class ServerlessCacheConfigurationDict(TypedDict):
    serverless_cache_name: NotRequired[str]
    engine: NotRequired[str]
    major_engine_version: NotRequired[str]
