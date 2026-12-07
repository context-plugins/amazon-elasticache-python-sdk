from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ModifyCacheSubnetGroupMessage(SdkBaseModel):
    cache_subnet_group_name: str = Field(alias="CacheSubnetGroupName")
    """The name for the cache subnet group. This value is stored as a lowercase string. Constraints: Must contain no
    more than 255 alphanumeric characters or hyphens. Example: mysubnetgroup"""

    cache_subnet_group_description: Optional[str] = Field(default=UNSET, alias="CacheSubnetGroupDescription")
    """A description of the cache subnet group."""

    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="SubnetIds")
    """The EC2 subnet IDs for the cache subnet group."""


class ModifyCacheSubnetGroupMessageDict(TypedDict):
    cache_subnet_group_name: str
    cache_subnet_group_description: NotRequired[str]
    subnet_ids: NotRequired[list[str]]
