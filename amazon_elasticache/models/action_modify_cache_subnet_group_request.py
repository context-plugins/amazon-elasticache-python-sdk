from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionModifyCacheSubnetGroupRequest(SdkBaseModel):
    action: Literal["ModifyCacheSubnetGroup"] = Field(default="ModifyCacheSubnetGroup", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    cache_subnet_group_name: str = Field(alias="CacheSubnetGroupName")
    """The name for the cache subnet group. This value is stored as a lowercase string. Constraints: Must contain no
    more than 255 alphanumeric characters or hyphens. Example: mysubnetgroup"""

    cache_subnet_group_description: Optional[str] = Field(default=UNSET, alias="CacheSubnetGroupDescription")
    """A description of the cache subnet group."""

    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="SubnetIds")
    """The EC2 subnet IDs for the cache subnet group."""


class ActionModifyCacheSubnetGroupRequestDict(TypedDict):
    action: Literal["ModifyCacheSubnetGroup"]
    version: Literal["2015-02-02"]
    cache_subnet_group_name: str
    cache_subnet_group_description: NotRequired[str]
    subnet_ids: NotRequired[list[str]]
