from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionTestFailoverRequest(SdkBaseModel):
    action: Literal["TestFailover"] = Field(default="TestFailover", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    replication_group_id: str = Field(alias="ReplicationGroupId")
    """The name of the replication group (console: cluster) whose automatic failover is being tested by this
    operation."""

    node_group_id: str = Field(alias="NodeGroupId")
    """The name of the node group (called shard in the console) in this replication group on which automatic failover is
    to be tested. You may test automatic failover on up to 15 node groups in any rolling 24-hour period."""


class ActionTestFailoverRequestDict(TypedDict):
    action: Literal["TestFailover"]
    version: Literal["2015-02-02"]
    replication_group_id: str
    node_group_id: str
