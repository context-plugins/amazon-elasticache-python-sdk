from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteCacheSubnetGroupMessage(SdkBaseModel):
    cache_subnet_group_name: str = Field(alias="CacheSubnetGroupName")
    """The name of the cache subnet group to delete. Constraints: Must contain no more than 255 alphanumeric characters
    or hyphens."""


class DeleteCacheSubnetGroupMessageDict(TypedDict):
    cache_subnet_group_name: str
