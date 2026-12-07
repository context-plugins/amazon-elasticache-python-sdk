from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GlobalNodeGroup(SdkBaseModel):
    global_node_group_id: Optional[str] = Field(default=UNSET, alias="GlobalNodeGroupId")
    """The name of the global node group"""

    slots: Optional[str] = Field(default=UNSET, alias="Slots")
    """The keyspace for this node group"""


class GlobalNodeGroupDict(TypedDict):
    global_node_group_id: NotRequired[str]
    slots: NotRequired[str]
