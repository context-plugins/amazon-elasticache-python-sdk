from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionStopMigrationRequest(SdkBaseModel):
    action: Literal["StopMigration"] = Field(default="StopMigration", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    serverless_cache_name: str = Field(alias="ServerlessCacheName")
    """The name of the serverless cache for which to stop the data sync."""


class ActionStopMigrationRequestDict(TypedDict):
    action: Literal["StopMigration"]
    version: Literal["2015-02-02"]
    serverless_cache_name: str
