from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AllowedNodeTypeModificationsMessage(SdkBaseModel):
    scale_up_modifications: Optional[list[str]] = Field(default=UNSET, alias="ScaleUpModifications")
    """A string list, each element of which specifies a cache node type which you can use to scale your cluster or
    replication group. When scaling up a Valkey or Redis OSS cluster or replication group using ModifyCacheCluster or
    ModifyReplicationGroup, use a value from this list for the CacheNodeType parameter."""

    scale_down_modifications: Optional[list[str]] = Field(default=UNSET, alias="ScaleDownModifications")
    """A string list, each element of which specifies a cache node type which you can use to scale your cluster or
    replication group. When scaling down a Valkey or Redis OSS cluster or replication group using ModifyCacheCluster or
    ModifyReplicationGroup, use a value from this list for the CacheNodeType parameter."""


class AllowedNodeTypeModificationsMessageDict(TypedDict):
    scale_up_modifications: NotRequired[list[str]]
    scale_down_modifications: NotRequired[list[str]]
