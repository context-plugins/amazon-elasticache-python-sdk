from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TestFailoverMessage(SdkBaseModel):
    replication_group_id: str = Field(alias="ReplicationGroupId")
    """The name of the replication group (console: cluster) whose automatic failover is being tested by this
    operation."""

    node_group_id: str = Field(alias="NodeGroupId")
    """The name of the node group (called shard in the console) in this replication group on which automatic failover is
    to be tested. You may test automatic failover on up to 15 node groups in any rolling 24-hour period."""


class TestFailoverMessageDict(TypedDict):
    replication_group_id: str
    node_group_id: str
