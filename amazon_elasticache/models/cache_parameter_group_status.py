from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CacheParameterGroupStatus(SdkBaseModel):
    cache_parameter_group_name: Optional[str] = Field(default=UNSET, alias="CacheParameterGroupName")
    """The name of the cache parameter group."""

    parameter_apply_status: Optional[str] = Field(default=UNSET, alias="ParameterApplyStatus")
    """The status of parameter updates."""

    cache_node_ids_to_reboot: Optional[list[str]] = Field(default=UNSET, alias="CacheNodeIdsToReboot")
    """A list of the cache node IDs which need to be rebooted for parameter changes to be applied. A node ID is a
    numeric identifier (0001, 0002, etc.)."""


class CacheParameterGroupStatusDict(TypedDict):
    cache_parameter_group_name: NotRequired[str]
    parameter_apply_status: NotRequired[str]
    cache_node_ids_to_reboot: NotRequired[list[str]]
