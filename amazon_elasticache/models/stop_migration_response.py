from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .serverless_cache import ServerlessCache, ServerlessCacheDict


class StopMigrationResponse(SdkBaseModel):
    serverless_cache: Optional[ServerlessCache] = Field(default=UNSET, alias="ServerlessCache")


class StopMigrationResponseDict(TypedDict):
    serverless_cache: NotRequired[ServerlessCacheDict]
