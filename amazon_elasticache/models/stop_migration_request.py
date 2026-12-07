from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StopMigrationRequest(SdkBaseModel):
    serverless_cache_name: str = Field(alias="ServerlessCacheName")
    """The name of the serverless cache for which to stop the data sync."""


class StopMigrationRequestDict(TypedDict):
    serverless_cache_name: str
